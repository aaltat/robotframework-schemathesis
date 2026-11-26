*** Settings ***
Resource       runner.resource

Suite Setup    Run Suite    ${1}


*** Variables ***
# The test app certificate is self-signed, so the schema download fails when TLS verification is on.
${MESSAGE}
...           SchemathesisLibrary could not create test cases: Could not load the schema from
...           https://127.0.0.1:8443/openapi.json: SSL verification problem\n[SSL: CERTIFICATE_VERIFY_FAILED]
...           certificate verify failed: self-signed certificate


*** Test Cases ***
Check Failure
    Check Start Error    ${LIBRARY_OUTPUT_XML}    ${MESSAGE}
