*** Settings ***
Variables        authentication.py
Library          Process
Library          SchemathesisLibrary
...                  url=https://127.0.0.1:8443/openapi.json
...                  max_examples=5
...                  tls_verify=False

Test Template    Wrapper


*** Test Cases ***
All Tests
    Wrapper    test_case_1


*** Keywords ***
Wrapper
    [Arguments]    ${case}
    # GET /user/{userid} needs the credentials given to Call, and the test app certificate is
    # self-signed. The replay gets the same status only with the sent headers and --insecure.
    ${response} =    Call    ${case}    auth=${BASIC_AUTH_TUPLE}
    ${curl} =    As CURL    ${case}    response=${response}
    ${replay} =    Run Process    ${curl} --silent --output /dev/null --write-out '\%{http_code}'    shell=True
    Should Be Equal As Integers    ${replay.stdout}    ${response.status_code}
