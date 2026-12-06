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
import pytest
import requests
import schemathesis
from requests.auth import HTTPDigestAuth
from robot import running
from robot.running.librarykeyword import LibraryKeyword
from robot.variables import Variables
from schemathesis.core.transport import Response

from src.SchemathesisLibrary import SchemathesisLibrary

SCHEMA = {
    "openapi": "3.0.0",
    "info": {"title": "Users", "version": "1"},
    "paths": {"/user": {"get": {"responses": {"200": {"description": "OK"}}}}},
}
KEYWORDS = ["Call", "Call And Validate", "Validate Response"]
DIGEST = HTTPDigestAuth("joulu", "pukki")
NOT_A_PAIR = (
    "Argument 'auth' got value '['joulu', 'pukki', 'extra']' (list) that cannot be converted to "
    "tuple[str, str], AuthBase or None."
)


def sign(request: requests.PreparedRequest) -> requests.PreparedRequest:
    request.headers["Authorization"] = "Token joulu"
    return request


@pytest.fixture(scope="module")
def keywords() -> dict[str, LibraryKeyword]:
    library = running.TestLibrary.from_code(SchemathesisLibrary, args=["url=http://127.0.0.1/openapi.json"])
    return {keyword.name: keyword for keyword in library.keywords}


@pytest.fixture
def variables() -> Variables:
    variables = Variables()
    variables["${CASE}"] = schemathesis.openapi.from_dict(SCHEMA)["/user"]["GET"].Case()
    variables["${RESPONSE}"] = Response(
        status_code=200, headers={}, content=b"", request=requests.PreparedRequest(), elapsed=0.0, verify=True
    )
    variables["@{PAIR}"] = ["joulu", "pukki"]
    variables["@{TRIPLE}"] = ["joulu", "pukki", "extra"]
    variables["${DIGEST}"] = DIGEST
    variables["${SIGN}"] = sign
    return variables


def resolve(keyword: LibraryKeyword, variables: Variables, *arguments: str) -> list[tuple[str, object]]:
    positional = ["${CASE}", "${RESPONSE}"] if keyword.name == "Validate Response" else ["${CASE}"]
    _, named = keyword.resolve_arguments([*positional, *arguments], variables=variables)
    return named


@pytest.mark.parametrize("keyword", KEYWORDS)
@pytest.mark.parametrize(
    ("argument", "expected"),
    [
        ("auth=${PAIR}", ("joulu", "pukki")),
        ("auth=('joulu', 'pukki')", ("joulu", "pukki")),
        ("auth=None", None),
        ("auth=${DIGEST}", DIGEST),
        ("auth=${SIGN}", sign),
    ],
    ids=["list", "literal", "none", "auth-object", "callable"],
)
def test_auth_is_accepted(
    keywords: dict[str, LibraryKeyword], variables: Variables, keyword: str, argument: str, expected: object
) -> None:
    assert resolve(keywords[keyword], variables, argument) == [("auth", expected)]


@pytest.mark.parametrize("keyword", KEYWORDS)
def test_auth_that_is_not_a_pair_is_rejected(
    keywords: dict[str, LibraryKeyword], variables: Variables, keyword: str
) -> None:
    with pytest.raises(ValueError) as error:
        resolve(keywords[keyword], variables, "auth=${TRIPLE}")

    assert str(error.value) == NOT_A_PAIR


@pytest.mark.parametrize("keyword", [*KEYWORDS, "As CURL"])
def test_case_that_is_not_a_case_is_rejected(
    keywords: dict[str, LibraryKeyword], variables: Variables, keyword: str
) -> None:
    variables["${CASE}"] = "test_case_1"

    with pytest.raises(ValueError) as error:
        resolve(keywords[keyword], variables)

    assert str(error.value) == "Argument 'case' got value 'test_case_1' that cannot be converted to Case."
