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
from fnmatch import fnmatchcase

import pytest
import requests
import schemathesis
from robot.utils import ErrorDetails
from schemathesis import Case, Response

from src.SchemathesisLibrary import SchemathesisLibrary

SCHEMA = {
    "openapi": "3.0.4",
    "info": {"title": "Teapot", "version": "1.0.0"},
    "paths": {
        "/teapot": {
            "get": {
                "parameters": [{"name": "token", "in": "query", "schema": {"type": "string"}}],
                "responses": {"200": {"description": "OK"}},
            }
        }
    },
}


@pytest.fixture
def library() -> SchemathesisLibrary:
    return SchemathesisLibrary(path="openapi.json")


@pytest.fixture
def case() -> Case:
    return schemathesis.openapi.from_dict(SCHEMA)["/teapot"]["GET"].Case()


def test_validate_response_fails_with_the_schemathesis_report(library: SchemathesisLibrary) -> None:
    operation = schemathesis.openapi.from_dict(SCHEMA)["/teapot"]["GET"]
    case = operation.Case(query={"token": "s3cr3t"}, headers={"Authorization": "Bearer s3cr3t"})
    request = requests.Request(
        "GET", "http://127.0.0.1/teapot?token=s3cr3t", headers={"Authorization": "Bearer s3cr3t"}
    ).prepare()
    response = Response(status_code=418, headers={}, content=b"", request=request, elapsed=0.0, verify=True)

    with pytest.raises(AssertionError) as failure:
        library.validate_response(case, response)

    assert ErrorDetails(failure.value).message == (
        "Schemathesis found 1 distinct failure\n"
        "\n"
        "- ST103 Undocumented status code\n"
        "\n"
        "    Received: 418\n"
        "    Documented: 200\n"
        "\n"
        "[418] I'm a Teapot:\n"
        "\n"
        "    <EMPTY>\n"
        "\n"
        "Reproduce with:\n"
        "\n"
        "    curl -X GET -H 'Authorization: [Filtered]' 'http://127.0.0.1/teapot?token=%5BFiltered%5D'"
    )


def test_call_connection_error_shows_how_to_reproduce_the_request(
    library: SchemathesisLibrary, case: Case
) -> None:
    with pytest.raises(requests.ConnectionError) as error:
        library.call(case, base_url="http://127.0.0.1:1")

    message = ErrorDetails(error.value).message
    # The cause text depends on the operating system, so a wildcard covers it.
    assert fnmatchcase(
        message,
        "ConnectionError: HTTPConnectionPool(host='127.0.0.1', port=1): Max retries exceeded with url: /teapot "
        "(Caused by *)\n"
        "\n"
        "Reproduce with:\n"
        "\n"
        "    curl -X GET http://127.0.0.1:1/teapot",
    ), message
