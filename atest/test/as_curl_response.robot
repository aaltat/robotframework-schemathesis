*** Settings ***
Resource          runner.resource

Suite Setup       Turn Off Sanitization And Run Suite
Suite Teardown    Remove Directory    ${CONFIG_DIR}    recursive=True


*** Variables ***
${CONFIG_DIR}    ${OUTPUT_DIR}${/}as_curl_response


*** Test Cases ***
Check All Cases
    Check Specific Test Logs
    ...    ${LIBRARY_OUTPUT_XML}
    ...    Converting
    ...    As Curl
    ...    number_of_tests=21
    ...    string_in_log=case to cURL


*** Keywords ***
Turn Off Sanitization And Run Suite
    # With sanitization on, the command carries [Filtered] and GET /user/{userid} rejects the replay.
    Create File    ${CONFIG_DIR}${/}schemathesis.toml
    ...    generation.mode = "positive"\n\n[output.sanitization]\nenabled = false\n
    Run Suite    cwd=${CONFIG_DIR}
