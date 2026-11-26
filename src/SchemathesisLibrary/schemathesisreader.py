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
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from DataDriver.AbstractReaderClass import AbstractReaderClass  # type: ignore
from DataDriver.ReaderConfig import TestCaseData  # type: ignore
from hypothesis import HealthCheck, Phase, Verbosity, given, settings
from hypothesis import strategies as st
from robot.api import logger
from robot.utils.importer import Importer  # type: ignore
from schemathesis import BaseSchema, Case, GenerationMode, openapi
from schemathesis.auths import GLOBAL_AUTH_STORAGE
from schemathesis.config import SchemathesisConfig
from schemathesis.core.errors import InvalidSchema, LoaderError
from schemathesis.core.output.sanitization import sanitized
from schemathesis.core.result import Ok


@dataclass
class Options:
    max_examples: int
    headers: dict[str, Any] | None = None
    path: "Path|None" = None
    url: str | None = None
    auth: str | None = None
    hook: str | None = None
    strict: bool = True
    base_url: str | None = None
    tls_verify: bool | str | None = None


class SchemathesisReader(AbstractReaderClass):
    options: "Options|None" = None

    def get_data_from_source(self) -> list[TestCaseData]:
        if not self.options:
            raise ValueError("Options must be set before calling get_data_from_source.")
        path = self.options.path
        if path and not Path(path).is_file():
            raise ValueError(f"Provided path '{path}' is not a valid file.")
        config, generation_mode = self._load_config()
        self._import_extensions()
        schema = _load_schema(self.options, config)
        if self.options.base_url:
            schema.config.update(base_url=self.options.base_url)
        if self.options.tls_verify is not None:
            schema.config.update(tls_verify=self.options.tls_verify)
        # Providers from the auth file take precedence over [auth] in schemathesis.toml, also on operations they skip
        auth_storage = GLOBAL_AUTH_STORAGE if self.options.auth and GLOBAL_AUTH_STORAGE.is_defined else None
        all_cases: list[TestCaseData] = []
        operation_count = 0
        invalid_operations: list[str] = []
        for op in schema.get_all_operations():
            operation_count += 1
            if isinstance(op, Ok):
                strategy = op.ok().as_strategy(generation_mode=generation_mode, auth_storage=auth_storage)
                add_examples(strategy.map(from_case), all_cases, self.options.max_examples)  # type: ignore
            else:
                invalid_operations.append(_describe_invalid_operation(op.err()))
        self._handle_invalid_operations(invalid_operations)
        self._ensure_test_cases_were_generated(all_cases, operation_count, len(invalid_operations))
        return all_cases

    def _ensure_test_cases_were_generated(
        self, all_cases: list[TestCaseData], operation_count: int, invalid_count: int
    ) -> None:
        """A run without test cases passes without testing anything, so it is always an error.

        The cause decides what the user has to go and look at, so it is part of the message.
        """
        if all_cases:
            return
        if operation_count == 0:
            reason = (
                "the schema contains no operations. Check the [[project.operations]] filters in "
                "schemathesis.toml and the filter hooks given with the hook argument."
            )
        elif invalid_count == operation_count:
            reason = "no part of the schema could be parsed."
        else:
            reason = "the schema was parsed, but no test case was generated from it."
        raise ValueError(f"No test cases were generated: {reason}")

    def _handle_invalid_operations(self, invalid_operations: list[str]) -> None:
        if not invalid_operations:
            return
        details = "\n".join(f"- {operation}" for operation in invalid_operations)
        message = f"Failed to parse these parts of the schema:\n{details}"
        if self.options is None or self.options.strict:
            raise ValueError(f"{message}\nUse strict=False to skip parts that can not be parsed.")
        logger.warn(f"{message}\nParts of the schema that can not be parsed are not tested.")

    def _load_config(self) -> tuple[SchemathesisConfig, GenerationMode]:
        config = SchemathesisConfig.discover()
        generation_mode = GenerationMode.POSITIVE
        if self.options is None:
            return config, generation_mode
        if config.config_path and config.projects.default.generation:
            logger.info(f"Config file path: {config.config_path}")
            if config.projects.default.generation.max_examples is not None:
                self.options.max_examples = config.projects.default.generation.max_examples
                logger.info(f"Using max_examples from config: {self.options.max_examples}")
            if modes := config.projects.default.generation.modes:
                generation_mode = modes[0]
                logger.info(f"Using first generation mode from config: {generation_mode}")
        else:
            logger.info("No schemathesis.toml config file found, using defaults")
        return config, generation_mode

    def _import_extensions(self) -> None:
        """Import auth and hook extensions, which register themselves as a side effect of the import.

        Must run before the schema is loaded, because loading dispatches the
        `before_load_schema` and `after_load_schema` hooks.
        """
        if not self.options:
            return
        if self.options.auth:
            import_extensions(self.options.auth)
            logger.info(f"Using auth extension from: {self.options.auth}")
        if not self.options.hook:
            return
        for hook in self.options.hook.split(";"):
            logger.info(f"Using hook extension from: {hook}")
            import_extensions(hook)


def _load_schema(options: Options, config: SchemathesisConfig) -> BaseSchema:
    try:
        if options.path:
            return openapi.from_path(options.path, config=config)
        if options.url:
            tls_kwargs: dict[str, Any] = {} if options.tls_verify is None else {"verify": options.tls_verify}
            return openapi.from_url(options.url, headers=options.headers or {}, config=config, **tls_kwargs)
    except LoaderError as error:
        # The Schemathesis message omits the schema location and keeps the reason in `extras`.
        location = sanitized(str(options.path or options.url), config.output.sanitization)
        message = "\n".join([f"Could not load the schema from {location}: {error.message}", *error.extras])
        raise LoaderError(error.kind, message) from error
    raise ValueError("Either 'url' or 'path' must be provided to SchemathesisLibrary.")


def _describe_invalid_operation(error: InvalidSchema) -> str:
    method = error.method.upper() if error.method else "UNKNOWN METHOD"
    path = error.path or "unknown path"
    return f"{method} {path}: {error.message}"


def from_case(case: Case) -> TestCaseData:
    return TestCaseData(
        test_case_name=f"{case.operation.label} - {case.id}",
        arguments={"${case}": case},
    )


def add_examples(strategy: st.SearchStrategy, container: list[TestCaseData], max_examples: int) -> None:
    @given(strategy)
    @settings(
        database=None,
        max_examples=max_examples,
        deadline=None,
        verbosity=Verbosity.quiet,
        phases=(Phase.generate,),
        suppress_health_check=list(HealthCheck),
    )
    def example_generating_inner_function(ex: Any) -> None:
        container.append(ex)

    example_generating_inner_function()


def import_extensions(library: str | Path) -> Any:
    """Import any extensions for SchemathesisLibrary."""
    importer = Importer("test library")
    lib = importer.import_module(library)
    logger.info(f"Imported extension module: {lib}")
    return lib
