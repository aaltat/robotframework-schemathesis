*** Settings ***
Resource       runner.resource
Resource       unsatisfiable.resource

Suite Setup    Run Suite


*** Test Cases ***
Check Operations Without Test Cases Are Skipped
    VAR    @{expected} =    GET /good
    ${operations} =    Get Tested Operations    ${LIBRARY_OUTPUT_XML}
    Should Be Equal    ${operations}    ${expected}

Check Warning Names Every Operation Without Test Cases
    VAR    ${warning} =
    ...    WARN: ${OPERATIONS_WITHOUT_CASES}
    ...    These operations are not tested.
    ...    separator=\n
    VAR    @{expected} =    ${warning}
    ${errors} =    Get Suite Errors    ${LIBRARY_OUTPUT_XML}
    Should Be Equal    ${errors}    ${expected}
