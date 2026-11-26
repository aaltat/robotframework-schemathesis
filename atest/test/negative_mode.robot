*** Settings ***
Resource          runner.resource

Suite Setup       Set Negative Mode And Run Suite
Suite Teardown    Remove Configuration File


*** Test Cases ***
Check Operations With Something To Negate Are Tested
    VAR    @{expected} =
    ...    GET /items/{item_id}
    ...    PUT /items/{item_id}
    ...    DELETE /items/{item_id}
    ...    GET /user/{userid}
    ${operations} =    Get Tested Operations    ${LIBRARY_OUTPUT_XML}
    Should Be Equal    ${operations}    ${expected}

Check Warning Names Operations With Nothing To Negate
    VAR    ${warning} =
    ...    WARN: Schemathesis skipped these operations:
    ...    - GET /: Impossible to generate negative test cases
    ...    separator=\n
    VAR    @{expected} =    ${warning}
    ${errors} =    Get Suite Errors    ${LIBRARY_OUTPUT_XML}
    Should Be Equal    ${errors}    ${expected}


*** Keywords ***
Set Negative Mode And Run Suite
    Create File    ${EXECDIR}/schemathesis.toml    generation.mode = "negative"\ngeneration.max-examples = 1\n
    Run Suite

Remove Configuration File
    Remove File    ${EXECDIR}/schemathesis.toml
