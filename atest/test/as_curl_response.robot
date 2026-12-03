*** Settings ***
Resource          runner.resource

Suite Setup       Turn Off Sanitization And Run Suite
Suite Teardown    Remove Configuration File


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
    Create File    ${EXECDIR}/schemathesis.toml    [output.sanitization]\nenabled = false\n
    Run Suite

Remove Configuration File
    Remove File    ${EXECDIR}/schemathesis.toml
