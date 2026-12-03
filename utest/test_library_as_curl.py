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
import json
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from DataDriver.ReaderConfig import ReaderConfig
from schemathesis import Case

from src.SchemathesisLibrary import SchemathesisLibrary
from src.SchemathesisLibrary.schemathesisreader import SchemathesisReader

SCHEMA = {
    "openapi": "3.0.0",
    "info": {"title": "Tenants", "version": "1"},
    "paths": {"/tenant": {"get": {"responses": {"200": {"description": "OK"}}}}},
}


class OkHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        pass


@pytest.fixture
def base_url() -> Iterator[str]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), OkHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


def generated_case(tmp_path: Path, base_url: str, **library_kwargs: Any) -> tuple[SchemathesisLibrary, Case]:
    path = tmp_path / "openapi.json"
    path.write_text(json.dumps(SCHEMA))
    library = SchemathesisLibrary(path=path, base_url=base_url, max_examples=1, **library_kwargs)
    case = SchemathesisReader(ReaderConfig()).get_data_from_source()[0].arguments["${case}"]
    return library, case


def test_as_curl_with_response_has_the_sent_headers_sanitized(
    tmp_path: Path, base_url: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    library, case = generated_case(tmp_path, base_url)
    response = library.call(case, headers={"X-Tenant": "acme"}, auth=("joulu", "pukki"))

    command = library.as_curl(case, response=response)

    assert command == f"curl -X GET -H 'X-Tenant: acme' -H 'Authorization: [Filtered]' {base_url}/tenant"
