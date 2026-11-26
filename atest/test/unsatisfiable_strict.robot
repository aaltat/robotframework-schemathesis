*** Settings ***
Resource       runner.resource
Resource       unsatisfiable.resource

Suite Setup    Run Suite    ${1}


*** Test Cases ***
Check Error Names Every Operation Without Test Cases
    VAR    ${message} =
    ...    SchemathesisLibrary could not create test cases: ${OPERATIONS_WITHOUT_CASES}
    ...    Use strict=False to skip them.
    ...    separator=\n
    Check Start Error    ${LIBRARY_OUTPUT_XML}    ${message}
