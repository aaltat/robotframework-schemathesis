*** Settings ***
Library          SchemathesisLibrary
...                  url=http://127.0.0.1:1/openapi.json

Test Template    Wrapper


*** Test Cases ***
All Tests
    test_case_1


*** Keywords ***
Wrapper
    [Arguments]    ${case}
    Log    Wrapper ran with ${case}
