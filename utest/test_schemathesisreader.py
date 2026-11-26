# Copyright 2025-     Tatu Aalto
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from collections.abc import Iterator
from pathlib import Path
from unittest.mock import MagicMock, Mock, patch

import pytest
from DataDriver.ReaderConfig import ReaderConfig  # type: ignore
from schemathesis import GenerationMode
from schemathesis.auths import GLOBAL_AUTH_STORAGE
from schemathesis.config import SchemathesisConfig
from schemathesis.core.errors import LoaderError
from schemathesis.core.result import Ok
from schemathesis.hooks import GLOBAL_HOOK_DISPATCHER

from src.SchemathesisLibrary.schemathesisreader import Options, SchemathesisReader

DEFAULT_MAX_EXAMPLES = 100
CONFIG_MAX_EXAMPLES_50 = 50
CONFIG_MAX_EXAMPLES_750 = 750
# CONFIG_MAX_EXAMPLES_100 = 100


@pytest.fixture
def mock_reader_config() -> Mock:
    mock_config = Mock()
    mock_config.file = None
    mock_config.encoding = None
    mock_config.dialect = None
    mock_config.delimiter = None
    mock_config.quotechar = None
    mock_config.escapechar = None
    mock_config.doublequote = None
    mock_config.skipinitialspace = None
    mock_config.lineterminator = None
    mock_config.sheet_name = None
    mock_config.list_separator = ","
    mock_config.handle_template_tags = None
    mock_config.kwargs = {}
    return mock_config


@patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover")
def test_load_config_no_config_file_uses_defaults(mock_discover: Mock, mock_reader_config: Mock) -> None:
    mock_config = Mock(spec=SchemathesisConfig)
    mock_config.config_path = None
    mock_discover.return_value = mock_config
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)

    config, generation_mode = reader._load_config()
    assert config == mock_config
    assert generation_mode == GenerationMode.POSITIVE
    assert reader.options.max_examples == DEFAULT_MAX_EXAMPLES


@patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover")
def test_load_config_with_max_examples_in_config(mock_discover: Mock, mock_reader_config: Mock) -> None:
    mock_config = Mock(spec=SchemathesisConfig)
    mock_config.config_path = Path("schemathesis.toml")
    mock_generation = Mock()
    mock_generation.max_examples = CONFIG_MAX_EXAMPLES_50
    mock_generation.modes = None
    mock_config.projects.default.generation = mock_generation
    mock_discover.return_value = mock_config
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)

    config, generation_mode = reader._load_config()
    assert config == mock_config
    assert generation_mode == GenerationMode.POSITIVE
    assert reader.options.max_examples == CONFIG_MAX_EXAMPLES_50


@patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover")
def test_load_config_with_generation_mode_in_config(mock_discover: Mock, mock_reader_config: Mock) -> None:
    mock_config = Mock(spec=SchemathesisConfig)
    mock_config.config_path = Path("schemathesis.toml")
    mock_generation = Mock()
    mock_generation.max_examples = None
    mock_generation.modes = [GenerationMode.NEGATIVE]
    mock_config.projects.default.generation = mock_generation
    mock_discover.return_value = mock_config
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)

    config, generation_mode = reader._load_config()
    assert config == mock_config
    assert generation_mode == GenerationMode.NEGATIVE
    assert reader.options.max_examples == DEFAULT_MAX_EXAMPLES  # Unchanged


@patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover")
def test_load_config_with_both_max_examples_and_modes(mock_discover: Mock, mock_reader_config: Mock) -> None:
    mock_config = Mock(spec=SchemathesisConfig)
    mock_config.config_path = Path("schemathesis.toml")
    mock_generation = Mock()
    mock_generation.max_examples = CONFIG_MAX_EXAMPLES_750
    mock_generation.modes = [GenerationMode.NEGATIVE, GenerationMode.POSITIVE]
    mock_config.projects.default.generation = mock_generation
    mock_discover.return_value = mock_config
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)

    config, generation_mode = reader._load_config()
    assert config == mock_config
    assert generation_mode == GenerationMode.NEGATIVE
    assert reader.options.max_examples == CONFIG_MAX_EXAMPLES_750


@patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover")
def test_load_config_with_empty_modes_list(mock_discover: Mock, mock_reader_config: Mock) -> None:
    mock_config = Mock(spec=SchemathesisConfig)
    mock_config.config_path = Path("schemathesis.toml")
    mock_generation = Mock()
    mock_generation.max_examples = None
    mock_generation.modes = []
    mock_config.projects.default.generation = mock_generation
    mock_discover.return_value = mock_config
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)

    config, generation_mode = reader._load_config()
    assert generation_mode == GenerationMode.POSITIVE
    assert config == mock_config


@patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover")
def test_load_config_with_max_examples_zero(mock_discover: Mock, mock_reader_config: Mock) -> None:
    mock_config = Mock(spec=SchemathesisConfig)
    mock_config.config_path = Path("schemathesis.toml")
    mock_generation = Mock()
    mock_generation.max_examples = None
    mock_generation.modes = None
    mock_config.projects.default.generation = mock_generation
    mock_discover.return_value = mock_config
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)
    reader._load_config()
    assert reader.options.max_examples == DEFAULT_MAX_EXAMPLES  # Not updated because config value is None


def test_get_data_from_source_raises_value_error_when_options_not_set(mock_reader_config: Mock) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = None
    with pytest.raises(ValueError, match="Options must be set before calling get_data_from_source"):
        reader.get_data_from_source()


def test_get_data_from_source_raises_value_error_for_invalid_path(mock_reader_config: Mock) -> None:
    reader = SchemathesisReader(mock_reader_config)
    invalid_path = Path("/nonexistent/file.yaml")
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES, path=invalid_path)

    with pytest.raises(ValueError, match="Provided path .* is not a valid file"):
        reader.get_data_from_source()


def test_get_data_from_source_raises_value_error_when_no_path_or_url(mock_reader_config: Mock) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=DEFAULT_MAX_EXAMPLES)

    with (
        patch("src.SchemathesisLibrary.schemathesisreader.SchemathesisConfig.discover"),
        pytest.raises(ValueError, match="Either 'url' or 'path' must be provided"),
    ):
        reader.get_data_from_source()


BROKEN_SCHEMA = """{
  "openapi": "3.0.0",
  "info": {"title": "Broken", "version": "1.0.0"},
  "paths": {
    "/good": {"get": {"responses": {"200": {"description": "ok"}}}},
    "/bad": {"get": {"parameters": [{"$ref": "#/components/parameters/DoesNotExist"}],
             "responses": {"200": {"description": "ok"}}}}
  }
}"""


@pytest.fixture
def broken_schema(tmp_path: Path) -> Path:
    schema = tmp_path / "broken.json"
    schema.write_text(BROKEN_SCHEMA)
    return schema


def test_strict_raises_when_an_operation_can_not_be_parsed(
    mock_reader_config: Mock, broken_schema: Path
) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=broken_schema, strict=True)

    with pytest.raises(ValueError, match=r"GET /bad"):
        reader.get_data_from_source()


def test_strict_is_the_default(mock_reader_config: Mock, broken_schema: Path) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=broken_schema)

    with pytest.raises(ValueError, match=r"Failed to parse these parts of the schema"):
        reader.get_data_from_source()


def test_not_strict_skips_operations_that_can_not_be_parsed(
    mock_reader_config: Mock, broken_schema: Path
) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=broken_schema, strict=False)

    cases = reader.get_data_from_source()

    assert len(cases) == 1
    assert "GET /good" in cases[0].test_case_name


@patch("src.SchemathesisLibrary.schemathesisreader.logger")
def test_not_strict_warns_about_operations_that_can_not_be_parsed(
    mock_logger: Mock, mock_reader_config: Mock, broken_schema: Path
) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=broken_schema, strict=False)

    reader.get_data_from_source()

    warning = mock_logger.warn.call_args.args[0]
    assert "GET /bad" in warning
    assert "Unresolvable reference" in warning


EMPTY_SCHEMA = """{
  "openapi": "3.0.0",
  "info": {"title": "Empty", "version": "1.0.0"},
  "paths": {}
}"""


@pytest.fixture
def empty_schema(tmp_path: Path) -> Path:
    schema = tmp_path / "empty.json"
    schema.write_text(EMPTY_SCHEMA)
    return schema


def test_raises_when_the_schema_has_no_operations(mock_reader_config: Mock, empty_schema: Path) -> None:
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=empty_schema)

    with pytest.raises(ValueError, match="schema contains no operations"):
        reader.get_data_from_source()


def test_raises_when_no_operation_could_be_parsed(mock_reader_config: Mock, tmp_path: Path) -> None:
    """Not being strict must not turn a completely unusable schema into a passing run."""
    schema = tmp_path / "all_broken.json"
    schema.write_text(
        BROKEN_SCHEMA.replace('"/good": {"get": {"responses": {"200": {"description": "ok"}}}},', "")
    )
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=schema, strict=False)

    with pytest.raises(ValueError, match="no part of the schema could be parsed"):
        reader.get_data_from_source()


GOOD_SCHEMA = """{
  "openapi": "3.0.0",
  "info": {"title": "Good", "version": "1.0.0"},
  "paths": {"/good": {"get": {"responses": {"200": {"description": "ok"}}}}}
}"""


def test_base_url_tells_where_cases_of_a_file_loaded_schema_are_sent(
    mock_reader_config: Mock, tmp_path: Path
) -> None:
    schema = tmp_path / "good.json"
    schema.write_text(GOOD_SCHEMA)
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=schema, base_url="http://127.0.0.1:8000/api")

    case = reader.get_data_from_source()[0].arguments["${case}"]

    assert "http://127.0.0.1:8000/api/good" in case.as_curl_command()


LOAD_SCHEMA_HOOKS = """import schemathesis


@schemathesis.hook
def before_load_schema(ctx, raw_schema) -> None:
    raw_schema["paths"]["/added"] = {"get": {"responses": {"200": {"description": "ok"}}}}


@schemathesis.hook
def after_load_schema(ctx, schema) -> None:
    schema.config.update(base_url="http://after-load-schema.example")
"""


@pytest.fixture
def load_schema_hooks(tmp_path: Path) -> Iterator[Path]:
    hooks = tmp_path / "load_schema_hooks.py"
    hooks.write_text(LOAD_SCHEMA_HOOKS)
    yield hooks
    GLOBAL_HOOK_DISPATCHER.unregister_all()


def test_load_schema_hooks_run_when_the_schema_is_loaded(
    mock_reader_config: Mock, tmp_path: Path, load_schema_hooks: Path
) -> None:
    """Hooks register on import, so they must be imported before the schema is loaded."""
    schema = tmp_path / "good.json"
    schema.write_text(GOOD_SCHEMA)
    reader = SchemathesisReader(mock_reader_config)
    reader.options = Options(max_examples=1, path=schema, hook=str(load_schema_hooks))

    cases = [data.arguments["${case}"] for data in reader.get_data_from_source()]

    assert {case.path for case in cases} == {"/good", "/added"}
    assert all("http://after-load-schema.example" in case.as_curl_command() for case in cases)


def test_auth_module_without_providers_leaves_auth_from_configuration_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "schemathesis.toml").write_text(
        'auth.basic = { username = "tomluser", password = "tomlpass" }'
    )
    schema = tmp_path / "good.json"
    schema.write_text(GOOD_SCHEMA)
    auth = tmp_path / "no_providers.py"
    auth.write_text("")
    monkeypatch.chdir(tmp_path)
    # Providers registered by other tests stay in the process-wide storage
    monkeypatch.setattr(GLOBAL_AUTH_STORAGE, "providers", [])
    reader = SchemathesisReader(ReaderConfig())
    reader.options = Options(max_examples=1, path=schema, auth=str(auth))

    case = reader.get_data_from_source()[0].arguments["${case}"]

    assert dict(case.headers) == {"Authorization": "Basic dG9tbHVzZXI6dG9tbHBhc3M="}


def test_schema_url_that_can_not_be_downloaded_is_sanitized() -> None:
    reader = SchemathesisReader(ReaderConfig())
    reader.options = Options(max_examples=1, url="http://user:secret@127.0.0.1:1/openapi.json?token=abc&v=1")

    with pytest.raises(LoaderError) as error:
        reader.get_data_from_source()

    assert str(error.value) == (
        "Could not load the schema from http://[Filtered]@127.0.0.1:1/openapi.json?token=%5BFiltered%5D&v=1: "
        "Connection failed\nFailed to establish a new connection: [Errno 111] Connection refused"
    )
