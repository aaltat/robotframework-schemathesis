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
from collections.abc import Callable
from contextlib import contextmanager
from copy import deepcopy
from typing import TYPE_CHECKING, Any, ClassVar
from urllib.parse import urlparse, urlunparse

from DataDriver import DataDriver  # type: ignore
from requests import RequestException
from requests.auth import AuthBase
from requests.sessions import Session
from requests.structures import CaseInsensitiveDict
from robot.api import logger
from robot.api.deco import keyword
from robot.result.model import TestCase as ResultTestCase  # type: ignore
from robot.result.model import TestSuite as ResultTestSuite  # type: ignore
from robot.running.model import TestCase, TestSuite  # type: ignore
from robot.utils.dotdict import DotDict  # type: ignore
from robotlibcore import DynamicCore  # type: ignore
from schemathesis import Case
from schemathesis.core import NotSet
from schemathesis.core.output.sanitization import sanitize_url, sanitize_value
from schemathesis.core.transport import Response
from schemathesis.errors import FailureGroup

from .schemathesisreader import Options, SchemathesisReader

if TYPE_CHECKING:
    from collections.abc import Iterator, Sequence
    from pathlib import Path

    from schemathesis.config import SanitizationConfig

__version__ = "3.1.3"


def _auth_converter(value: Callable) -> Callable:
    """An authentication object such as ``requests.auth.HTTPDigestAuth``, or any other callable
    [requests authentication](https://requests.readthedocs.io/en/latest/user/authentication/) accepts.
    """
    return value


def _case_converter(value: Case) -> Case:
    """The Schemathesis
    [Case](https://schemathesis.readthedocs.io/en/stable/reference/python/#schemathesis.Case)
    the library generated: the ``${case}`` argument of the test template keyword.
    """
    return value


@contextmanager
def _failure_message() -> "Iterator[None]":
    """Re-raise check failures and request errors so Robot Framework shows Schemathesis' report and notes."""
    try:
        yield
    except FailureGroup as exc:
        raise AssertionError(exc.message.strip()) from exc
    except RequestException as exc:
        if notes := getattr(exc, "__notes__", None):
            exc.args = ("\n".join([str(exc), *notes]),)
            del exc.__notes__
        raise


class SchemathesisLibrary(DynamicCore):
    """SchemathesisLibrary is a library for validating API schema using Schemathesis tool.

    Example usage of the library and the [Call And Validate] keyword

    Library must be imported with the ``url`` or ``path`` argument to specify the
    OpenAPI schema. The library uses
    [DataDriver](https://github.com/Snooz82/robotframework-datadriver) to generate
    test cases from the OpenAPI schema by using
    [Schemathesis](https://github.com/schemathesis/schemathesis). The library
    creates test cases that takes one argument, ``${case}``, which is a
    Schemathesis
    [Case](https://schemathesis.readthedocs.io/en/stable/reference/python/#schemathesis.Case)
    object. The `Call And Validate` keyword can be used to call and validate
    the case. The keyword will log the request and response details.

    # Logging And Sanitization

    Keywords log the request and the response at ``INFO`` level, so the log shows what a test
    actually sent and got back without having to rerun the suite at ``DEBUG`` level. Logged are
    the case that was generated, the request method, URL, headers, cookies and body, and the
    response status code, headers, cookies and body.

    Cookies are logged one by one rather than as the ``Cookie`` and ``Set-Cookie`` headers that
    carry them. Those header names mark the whole header as sensitive, so it is written to the
    log as ``[Filtered]``; sanitizing the cookies inside it separately keeps their names, and
    keeps the value of every cookie that holds nothing sensitive.

    Be aware of what that costs. A cookie is sanitized on its name like everything else, so a
    session cookie named ``session`` or ``token`` is filtered, but one named ``sid`` matches no
    marker and its value is written to the log as it is. Add the names your API uses to
    ``[output.sanitization]`` in ``schemathesis.toml`` if that is not what you want.

    Credentials in the logged details are replaced with ``[Filtered]`` before anything is written
    to the Robot Framework log. Headers, cookies, path parameters, the request URL and JSON
    request and response bodies are all sanitized. A body in some other format can not be
    inspected and is logged as it is.

    Which values count as sensitive is decided by Schemathesis, not by this library, and
    the rules are the same ones the ``schemathesis`` command line tool uses. Matching is
    done on the name of the value, both against a list of well known names such as
    ``Authorization`` and ``Cookie``, and against markers such as ``key``, ``token`` and
    ``secret`` that are looked for anywhere in the name. This means that a header named
    ``key1`` is filtered as well, because it contains the marker ``key``.

    The names, the markers and the replacement text can be changed, and sanitization can
    be turned off altogether, with the ``[output.sanitization]`` table in the
    ``schemathesis.toml`` configuration file. See the Schemathesis
    [configuration](https://schemathesis.readthedocs.io/en/stable/reference/configuration/)
    documentation for the details.

    Bodies are logged in full, they are not truncated. A suite that generates many cases against
    an operation with large payloads writes all of it to ``output.xml``, which can make the file
    big.

    Example:
    ```robotframework
    *** Settings ***
    Library             SchemathesisLibrary    url=http://127.0.0.1/openapi.json

    Test Template       Wrapper

    *** Test Cases ***
    All Tests   # This test is deleted by DataDriver
        Wrapper    test_case_1

    *** Keywords ***
    Wrapper
        [Arguments]    ${case}
        Call And Validate    ${case}
    ```
    """

    ROBOT_LIBRARY_VERSION = __version__
    ROBOT_LISTENER_API_VERSION = 3
    ROBOT_LIBRARY_SCOPE = "TEST SUITE"
    ROBOT_LIBRARY_DOC_FORMAT = "Markdown"
    # Docstrings of the converters are the Data types entries in libdoc
    ROBOT_LIBRARY_CONVERTERS: ClassVar[dict[type, Callable]] = {
        AuthBase: _auth_converter,
        Case: _case_converter,
    }

    def __init__(  # noqa: PLR0913
        self,
        *,
        headers: "dict[str, Any]|None" = None,
        max_examples: int | None = None,
        path: "Path|None" = None,
        url: "str|None" = None,
        auth: str | None = None,
        hook: str | None = None,
        strict: bool = True,
        base_url: str | None = None,
        tls_verify: "bool|Path|None" = None,
    ) -> None:
        """
        Arguments:
            headers:
                Optional HTTP headers to be used when schema is downloaded from ``url``.
                Argument is only needed when the schema is downloaded from a URL and there is need to pass example
                authentication headers to the endpoint. The ``headers`` is not used in the API calls are made during
                test execution.
            max_examples:
                Number of test cases per operation, across all modes. The argument wins over
                ``max-examples`` in ``schemathesis.toml``. Without the argument the file applies,
                and with neither, 100.
            path:
                Path to the OpenAPI schema file. Using either ``path`` or ``url`` is mandatory.
            url:
                URL where the OpenAPI schema can be downloaded.
            auth:
                Optional authentication class to be used passed for Schemathesis authentication when test cases are executed.
                Argument is used to create Schemathesis
                [dynamic token](https://schemathesis.readthedocs.io/en/stable/guides/auth/#dynamic-token-authentication)
                authentication for the test cases. The dynamic token generation class should follow the Schemathesis
                documentation. The only addition is the import and importing the class must follow the Robot Framework library
                [import rules](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#specifying-library-to-import).
                Example if importing with filename, filename much match to the class name. See example from
                [README.md](https://github.com/aaltat/robotframework-schemathesis?tab=readme-ov-file##dynamic-token-authentication)
                file. Providers in the file take precedence over ``[auth]`` in ``schemathesis.toml``.
                Operations they skip with ``apply_to``, ``skip_for`` or a ``get`` that returns ``None``
                get no credentials.
            hook:
                Optional Schemathesis [hook](https://schemathesis.readthedocs.io/en/stable/guides/extending/). The
                argument can be used to specify Schemathesis hooks to modify the generated test cases. The hooks
                implementation must follow the Schemathesis documentation:
                [Hooks](https://schemathesis.readthedocs.io/en/stable/guides/extending/) importing follows same
                rules as importing
                [test libraries](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#specifying-library-to-import)
                in Robot Framework. Multiple hooks can be specified by separating them with semicolon (;).
            strict:
                Whether a problem that would silently reduce test coverage is an error. Defaults to
                ``True``. See the Strict Mode section below for details.
            base_url:
                Optional base URL where requests are sent, overriding the servers declared in the
                schema. Needed mostly when the schema is read from a file. A ``base_url`` given to a
                keyword wins over this one. See the Base URL section below for details.
            tls_verify:
                ``False`` turns off TLS certificate verification, ``True`` turns it on, and a path
                to a CA bundle file verifies with that bundle. The argument wins over ``tls-verify``
                in ``schemathesis.toml``. Without the argument the file applies, and with neither,
                verification is on. Applies to downloading the schema from ``url``, to [Call] and
                [Call And Validate], with or without a ``session``, to the extra requests checks
                send in [Validate Response], and to the command [As cURL] returns. ``tls-verify``
                in ``schemathesis.toml`` does not apply to downloading the schema.
                Schemathesis ignores ``verify`` on a ``session``, so set it here. Example:
                ``Library    SchemathesisLibrary    url=https://localhost/openapi.json    tls_verify=False``


        ``path`` and ``url`` are mutually exclusive, only one of them should be used to specify the OpenAPI schema location.

        # Configuration File

        The library reads ``schemathesis.toml`` from the directory you run ``robot`` in. Without one
        there, it searches parent directories up to your repository root or the filesystem root.

        See the Schemathesis
        [configuration](https://schemathesis.readthedocs.io/en/stable/reference/configuration/) documentation
        for all options; settings such as ``base-url`` and ``checks`` apply too.

        You set how many test cases you get, and what kind, with two settings:

        - ``max-examples``: test cases per operation, across all modes. The library
          ``max_examples`` argument wins over it.
        - ``mode``: ``positive`` sends valid data, ``negative`` invalid data, ``all`` both. Defaults to
          ``all`` with or without the file, as in Schemathesis. The test name includes the mode, for
          example ``POST /items - negative - 5mK2pQ``. A test with invalid data fails when the API
          answers with a status the schema does not document, or when the
          [negative_data_rejection](https://schemathesis.readthedocs.io/en/stable/reference/checks/#negative_data_rejection) check
          fails: the API accepted the data, or rejected it with a status the check does not expect.
          ``expected-statuses`` under ``[checks.negative_data_rejection]`` sets the
          statuses the check expects. Set ``mode = "positive"`` to send only valid requests.

        Put them at the top level, in a ``[[project]]`` block whose ``title`` matches the schema
        ``info.title``, or in ``[[operations]]`` for selected operations:

        ```toml
        [generation]
        max-examples = 5

        [[operations]]
        include-path = "/users"

        [operations.generation]
        mode = "positive"
        ```

        # Base URL

        The base URL tells where requests are sent. A schema loaded with ``url`` gets it from the
        servers the schema declares, or from the ``url`` itself, but a schema loaded with ``path``
        often declares none. Then the base URL must be given, either for the whole suite with the
        library ``base_url`` argument, or for one keyword call with the keyword ``base_url``
        argument. When both are given, the keyword argument wins.

        [Validate Response] also needs a base URL, because some checks send extra requests while
        validating, example ``ignored_auth`` checks that the API refuses requests without
        authentication. Unless the keyword is given a ``base_url``, it uses the base URL the response
        was sent to, so the extra requests go to the same server that answered [Call]. If that can
        not be told from the response, example because a redirect was followed, the library
        ``base_url`` is used and a warning is logged. If there is no base URL at all, the keyword fails.

        ```robotframework
        *** Settings ***
        Library             SchemathesisLibrary
        ...                     path=${CURDIR}/openapi.json
        ...                     base_url=http://127.0.0.1/
        ```

        # Strict Mode

        Not every operation in a schema can be turned into test cases. An operation is skipped by
        Schemathesis when it can not be parsed, for example when it refers to a component that does
        not exist in the schema, or when one of its parameters is malformed. Such an operation is
        never tested.

        This is what the ``strict`` argument is about. With the default ``strict=True`` the library
        generates no tests and fails the template test with an error that names every operation it
        could not parse. With ``strict=False`` the operations are skipped, a warning that names them
        is written to the log, and the rest of the schema is tested as usual.

        ```robotframework
        *** Settings ***
        Library             SchemathesisLibrary
        ...                     url=http://127.0.0.1/openapi.json
        ...                     strict=False
        ```

        Choose ``strict=False`` when you knowingly work against a schema that has parts you can not
        fix, and you would rather test the parts that do work. Be aware of what it costs: the skipped
        operations are not tested, the suite still passes, and the only sign that your coverage
        shrank is a warning in the log. That is why the default is ``True``.

        ``strict`` has no effect when the schema produces no test cases at all: the library fails the
        template test, because a suite without test cases passes without testing anything.
        """
        self.ROBOT_LIBRARY_LISTENER = self
        SchemathesisReader.options = Options(
            headers=headers,
            max_examples=max_examples,
            path=path,
            url=url,
            auth=auth,
            hook=hook,
            strict=strict,
            base_url=base_url,
            tls_verify=tls_verify if tls_verify is None or isinstance(tls_verify, bool) else str(tls_verify),
        )
        self.data_driver = DataDriver(reader_class=SchemathesisReader)
        DynamicCore.__init__(self, [])

    def _start_suite(self, data: TestSuite, result: ResultTestSuite) -> None:
        if not data.tests:
            # A suite initialization file has no tests to replace.
            return
        template_test = data.tests[0]
        try:
            self.data_driver._start_suite(data, result)
        except Exception as error:
            # A suite without a template keeps its own tests.
            if not template_test.template:
                raise
            # Robot Framework logs listener errors without failing a test, so the template test
            # carries the error. A test error skips the keywords and fails the test in a dry run too.
            data.tests.clear()
            data.tests.create(
                name=template_test.name,
                tags=template_test.tags,
                lineno=template_test.lineno,
                error=f"SchemathesisLibrary could not create test cases: {error}",
            )

    def _start_test(self, data: TestCase, result: ResultTestCase) -> None:
        self.data_driver._start_test(data, result)

    @keyword
    def call_and_validate(
        self,
        case: Case,
        *,
        base_url: str | None = None,
        headers: dict[str, Any] | None = None,
        auth: tuple[str, str] | AuthBase | None = None,
        session: Session | None = None,
    ) -> Response:
        """Call and validate a Schemathesis case.

        Example:
        ```robotframework
        *** Settings ***
        Library             SchemathesisLibrary
        ...                     url=http://127.0.0.1/openapi.json
        Test Template       Wrapper

        *** Test Cases ***
        All Tests
            Wrapper    test_case_1    # Test is replaced by DataDriver with generated test cases

        *** Keywords ***
        Wrapper
            ${response} =    Call And Validate    ${case}
        ```

        Arguments:
            case:
                The Schemathesis
                [Case](https://schemathesis.readthedocs.io/en/stable/reference/python/#schemathesis.Case)
                to be called and validated.
            base_url:
                Optional base URL to override the one defined in the schema. Need mostly when schema is read from
                a file.
            headers:
                Optional HTTP headers to be added when calling the API endpoint.
            auth:
                Optional authentication, in any form
                [requests authentication](https://requests.readthedocs.io/en/latest/user/authentication/)
                accepts. For basic authentication pass a username and password pair: ``auth=${AUTH}``
                (not ``@{AUTH}``) with ``@{AUTH}    joulu    pukki`` in ``*** Variables ***``, or
                ``auth=('joulu', 'pukki')``. Other schemes take an authentication object, example
                ``${AUTH} =    Evaluate    requests.auth.HTTPDigestAuth('joulu', 'pukki')``. Anything else
                fails the keyword with a conversion error that names ``auth``.
            session:
                Optional request session to be used when calling the case. Argument can be used to pass
                a pre-configured HTTP session and it must be an instance of
                [requests.session.Session](https://requests.readthedocs.io/en/latest/user/advanced/#session-objects)
                . If, example, session is created by using `RequestsLibrary`, then current session can be obtained
                by following way from python code:
                ```python
                from robot.libraries.BuiltIn import BuiltIn

                def get_request_session():
                    request_library = BuiltIn().get_library_instance("RequestsLibrary")
                    return request_library._cache.current
                ```

                Then this can be used in test case like:
                ```robotframework
                *** Settings ***
                Library             RequestsLibrary
                Library             SchemathesisLibrary
                ...                     url=http://127.0.0.1/openapi.json
                Library             ${CURDIR}/request_session.py
                Test Template       Wrapper

                *** Test Cases ***
                All Tests
                    Wrapper    test_case_1

                *** Keywords ***
                Wrapper
                    [Arguments]    ${case}
                    Create Session
                    ...    session    http://127.0.0.1/
                    ${session} =    Get Request Session
                    Call And Validate
                    ...    ${case}
                    ...    headers=&{BASIC_AUTH_HEADERS}
                    ...    session=${session}
                ```

                Schemathesis ignores ``verify`` on the session. Use the library ``tls_verify``
                argument to turn off TLS certificate verification.

        Returns:
            [Schemathesis Response](https://schemathesis.readthedocs.io/en/stable/reference/python/#schemathesis.Response)
            object. Can be used to further validate the response, example check specific headers or response
            body.
        """
        headers = self._dot_dict_to_dict(headers) if headers else None
        self.info(f"Case: {case.path} | {case.method} | {self._sanitize(case, case.path_parameters)}")
        self._log_case(case, headers)
        if session:
            self.info("Using provided session for the request.")
        auth_kwargs = self._auth_kwargs(auth)
        with _failure_message():
            return case.call_and_validate(
                base_url=base_url,
                headers=headers,
                session=session,
                additional_checks=[self._log_exchange],
                **auth_kwargs,
            )

    @keyword
    def call(
        self,
        case: Case,
        *,
        base_url: str | None = None,
        headers: dict[str, Any] | None = None,
        auth: tuple[str, str] | AuthBase | None = None,
        session: Session | None = None,
    ) -> Response:
        """Call a Schemathesis case without validation.

        The `Call` and `Validate Response` keywords can be used together
        to call a case and validate the response.

        ```robotframework
        *** Settings ***
        Library             SchemathesisLibrary
        ...                     url=http://127.0.0.1/openapi.json
        Test Template       Wrapper

        *** Test Cases ***
        All Tests
            Wrapper    test_case_1    # Test is replaced by DataDriver with generated test cases

        *** Keywords ***
        Wrapper
            ${response} =    Call    ${case}
            Validate Response
            ...    ${case}    ${response}
        ```

        Arguments:
            case:
                The Schemathesis
                [Case](https://schemathesis.readthedocs.io/en/stable/reference/python/#schemathesis.Case|Case)
                to be called and validated.
            base_url:
                Optional base URL to override the one defined in the schema. Need mostly when schema is read
                from a file.
            headers:
                Optional HTTP headers to be added when calling the API endpoint.
            auth:
                Optional authentication, in the forms [Call And Validate] accepts.
            session:
                Optional request session to be used when calling the case. See [Call And Validate] keyword
                for example of using ``session`` argument.

        Returns:
            [Schemathesis Response](https://schemathesis.readthedocs.io/en/stable/reference/python/#schemathesis.Response)
            object. Can be used to further validate the response, example check specific headers
            or response body.
        """
        headers = self._dot_dict_to_dict(headers) if headers else None
        self.info(f"Calling case: {case.path} | {case.method} | {self._sanitize(case, case.path_parameters)}")
        self._log_case(case, headers)
        if session:
            self.info("Using provided session for the request.")
        auth_kwargs = self._auth_kwargs(auth)
        with _failure_message():
            response = case.call(base_url=base_url, headers=headers, session=session, **auth_kwargs)
        self._log_request(case, response)
        self._log_response(case, response)
        return response

    @keyword
    def validate_response(
        self,
        case: Case,
        response: Response,
        headers: dict[str, Any] | None = None,
        auth: tuple[str, str] | AuthBase | None = None,
        base_url: str | None = None,
    ) -> None:
        """Validate a Schemathesis response.

        The response is validated against the case's expectations.
        The [Call] and [Validate Response] keywords can be used together
        to call a case and validate the response. See the example from
        [Call] keyword documentation.

        Arguments:
            case:
                The Schemathesis case to be validated against.
            response:
                The Schemathesis response to be validated. Returned by `Call` keyword.
            headers:
                Optional HTTP headers to be added when calling the API endpoint.
            auth:
                Optional authentication, in the forms [Call And Validate] accepts.
            base_url:
                Optional base URL where the checks send the extra requests they make while validating,
                example the requests without authentication made by the ``ignored_auth`` check. When not
                given, the base URL the response was sent to is used, so there is rarely need to set it.
                See the Base URL section in the library introduction for details.

        Raises:
            ValueError: When no base URL is known: it is not given, it can not be told from the
                response and the schema declares no server.
        """
        headers = self._dot_dict_to_dict(headers) if headers else None
        self.info(f"Validating response: {response.status_code} | {self._sanitize(case, response.headers)}")
        transport_kwargs: dict[str, Any] = {}
        if auth:
            transport_kwargs["auth"] = auth
        if headers:
            transport_kwargs["headers"] = headers
        transport_kwargs["base_url"] = base_url or self._validation_base_url(case, response)
        with _failure_message():
            case.validate_response(response=response, headers=headers, transport_kwargs=transport_kwargs)
        self.info("Response validation passed.")

    @keyword(name="As cURL")
    def as_curl(self, case: Case, *, response: Response | None = None) -> str:
        """Convert a Schemathesis case to a cURL command.

        Credentials in the command read ``[Filtered]``, unless ``[output.sanitization]`` in
        ``schemathesis.toml`` has ``enabled = false``.

        Example:
        ```robotframework
        *** Settings ***
        Library             SchemathesisLibrary
        ...                     url=http://127.0.0.1/openapi.json
        Test Template       Wrapper

        *** Test Cases ***
        All Tests
            Wrapper    test_case_1    # Test is replaced by DataDriver with generated test cases

        *** Keywords ***
        Wrapper
            [Arguments]    ${case}
            ${response} =    Call    ${case}
            ${curl_command} =    As cURL    ${case}    response=${response}
            Log    ${curl_command}
        ```

        Arguments:
            case:
                The Schemathesis case to be converted.
            response:
                Optional response of [Call] or [Call And Validate] for ``case``. Adds the headers
                the request was sent with.

        Returns:
            The cURL command for the case.
        """
        self.info(
            f"Converting case to cURL: {case.path} | {case.method} | {self._sanitize(case, case.path_parameters)}"
        )
        self._log_case(case)
        headers = None if response is None else dict(response.request.headers)
        verify = case.operation.schema.config.tls_verify_for(operation=case.operation)
        curl_command = case.as_curl_command(headers=headers, verify=verify is not False)
        self.debug(f"Generated cURL command: {curl_command}")
        return curl_command

    def info(self, message: str) -> None:
        logger.info(message)

    def debug(self, message: str) -> None:
        logger.debug(message)

    def warn(self, message: str) -> None:
        logger.warn(message)

    def _log_case(
        self,
        case: Case,
        headers: "dict[str, Any]|None" = None,
    ) -> None:
        body = case.body if not isinstance(case.body, NotSet) else "Not set"
        case_headers = headers or case.headers
        self.info(
            f"Case headers {self._sanitize(case, case_headers)!r} body {self._sanitize(case, body)!r} "
            f"cookies {self._sanitize(case, case.cookies)!r} "
            f"path parameters {self._sanitize(case, case.path_parameters)!r}"
        )

    def _log_request(self, case: Case, response: Response) -> None:
        cookie_header = response.request.headers.get("Cookie")
        self.info(
            f"Request: {response.request.method} {self._sanitize_url(case, response.request.url)} "
            f"headers: {self._sanitize(case, response.request.headers)!r} "
            f"cookies: {self._cookies(case, self._text(cookie_header).split(';') if cookie_header else [])!r} "
            f"body: {self._sanitize_body(case, response.request.body)!r}"
        )

    def _log_exchange(self, ctx: Any, response: Response, case: Case) -> None:  # noqa: ARG002
        """Log the request and the response, as a Schemathesis check.

        The logging is registered as a check so that a test that failed gets a log too.
        ``call_and_validate`` raises instead of returning when a check fails, and the failure
        it raises carries no response, so logging after the call only ever describes the cases
        that passed, which are the ones nobody needs to look at. A check runs whatever the
        other checks make of the response, and it runs against the response that was actually
        validated, the replayed one when a stale token had to be refreshed.
        """
        self._log_request(case, response)
        self._log_response(case, response)

    def _log_response(self, case: Case, response: Response) -> None:
        """Log the response that came back.

        The body is decoded leniently on purpose. ``Response.text`` raises on a payload that
        is not valid text, and by the time this runs the request has been made and any checks
        have already had their say, so a binary body must not be what turns a test red.
        """
        set_cookie = [self._text(value).split(";", 1)[0] for value in response.headers.get("set-cookie", [])]
        self.info(
            f"Response: {response.status_code} "
            f"headers: {self._sanitize(case, response.headers)!r} "
            f"cookies: {self._cookies(case, set_cookie)!r} "
            f"body: {self._sanitize_body(case, response.text_lossy())!r}"
        )

    def _cookies(self, case: Case, pairs: "Sequence[str]") -> dict[str, str]:
        """Return the cookies in ``name=value`` pairs taken off a cookie header.

        Cookies travel inside a header whose name marks the whole thing as sensitive, so the
        header itself is logged as ``[Filtered]`` and says nothing about what was sent. Taking
        the cookies out of it and sanitizing them one by one keeps their names, and keeps the
        value of every cookie whose name holds nothing sensitive.

        The pairs are split by hand rather than handed to ``http.cookies``, which is built to
        read cookies rather than to describe them: it stops at the first segment it can not
        parse and drops everything after it, and it swallows a cookie whose name happens to be
        an attribute name such as ``path``. Both are names a generated case can produce, and a
        log that silently leaves out what was sent is worse than no log at all.
        """
        cookies = {}
        for pair in pairs:
            name, separator, value = pair.partition("=")
            name = name.strip()
            if separator and name:
                cookies[name] = value.strip()
        return self._sanitize(case, cookies)

    def _text(self, value: "str|bytes") -> str:
        return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else value

    def _validation_base_url(self, case: Case, response: Response) -> str:
        """Return the base URL the checks send their extra requests to.

        The base URL the response was sent to comes first, so the extra requests go to the
        same server that answered. When that can not be told, the base URL Schemathesis would
        use otherwise is the fallback, which is the library ``base_url`` when one is given.
        Without any base URL Schemathesis would fail with an error that tells to pass
        ``base_url`` to ``Case.call``, which a Robot Framework user can not do.
        """
        base_url = self._response_base_url(case, response)
        if base_url is not None:
            return base_url
        base_url = case.operation.schema.get_base_url()
        response_url = self._sanitize_url(case, response.request.url)
        if not urlparse(base_url).netloc:
            raise ValueError(
                f"Validate Response needs a base URL, but it could not be told from the response URL "
                f"{response_url} and the schema declares no server: "
                f"pass base_url= to the keyword or on library import."
            )
        self.warn(
            f"Could not tell the base URL from the response URL {response_url}, using {base_url} instead."
        )
        return base_url

    def _response_base_url(self, case: Case, response: Response) -> "str|None":
        """Return the base URL the response was actually sent to.

        Checks such as ``ignored_auth`` send extra requests while validating, and those must go to
        the server that answered. The base URL is what is left of the request URL once the
        operation path is cut off its end, so a server path prefix such as ``/api/v1`` is kept.
        """
        parsed = urlparse(self._text(response.request.url or ""))
        path = case.formatted_path
        if not parsed.netloc or not parsed.path.endswith(path):
            return None
        return urlunparse(
            parsed._replace(path=parsed.path.removesuffix(path), params="", query="", fragment="")
        )

    def _auth_kwargs(self, auth: "tuple[str, str]|AuthBase|None") -> dict[str, Any]:
        """Only forward ``auth`` when it is set.

        ``auth`` is not a named argument of the Schemathesis ``Case`` methods, it ends up in
        their ``**kwargs`` and overwrites whatever the transport resolved. Forwarding ``None``
        therefore silently drops the authentication an auth provider assigned to the case.
        """
        return {} if auth is None else {"auth": auth}

    def _sanitization_config(self, case: Case) -> "SanitizationConfig|None":
        config = case.operation.schema.config.output.sanitization
        return config if config.enabled else None

    def _sanitize(self, case: Case, value: Any) -> Any:
        """Return a sanitized copy of ``value``.

        Sanitization happens on a copy on purpose: ``sanitize_value`` replaces values in
        place, and sanitizing the case itself would strip the credentials off the request
        that is about to be sent.
        """
        config = self._sanitization_config(case)
        if config is None or not isinstance(value, dict | list | CaseInsensitiveDict):
            return value
        sanitized = deepcopy(value)
        sanitize_value(sanitized, config=config)
        return sanitized

    def _sanitize_body(self, case: Case, body: Any) -> Any:
        """Return a sanitized copy of a serialized request or response body.

        A body that went over the wire is bytes or a string, so it has to be parsed back into
        a structure before the values in it can be replaced. A body that is not JSON can not be
        inspected and is returned untouched, and so is a body that holds nothing sensitive,
        which keeps it in the exact form it was sent in. A sanitized body keeps its type, so
        that what a body holds does not change the form it is logged in.
        """
        if not isinstance(body, str | bytes):
            return self._sanitize(case, body)
        if self._sanitization_config(case) is None:
            return body
        try:
            parsed = json.loads(body)
        except (ValueError, TypeError):
            return body
        if not isinstance(parsed, dict | list):
            return body
        sanitized = self._sanitize(case, parsed)
        if sanitized == parsed:
            return body
        serialized = json.dumps(sanitized)
        return serialized.encode() if isinstance(body, bytes) else serialized

    def _sanitize_url(self, case: Case, url: "str|None") -> "str|None":
        config = self._sanitization_config(case)
        if config is None or url is None:
            return url
        return sanitize_url(url, config=config)

    def _dot_dict_to_dict(self, dot_dict: dict[str, Any]) -> dict[str, Any]:
        if isinstance(dot_dict, DotDict):
            return dict(dot_dict)
        return dot_dict
