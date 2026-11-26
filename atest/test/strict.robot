*** Settings ***
Resource       runner.resource

Suite Setup    Run Suite    ${1}


*** Variables ***
${MESSAGE}
...           SchemathesisLibrary could not create test cases: Failed to parse these parts of the schema:\n
...           - GET /bad: Unresolvable reference in the schema\n
...           \n
...           Error details:\n
...           ${SPACE * 4}Reference: #/components/parameters/DoesNotExist\n
...           ${SPACE * 4}Component does not exist in the schema.\n
...           Use strict=False to skip parts that can not be parsed.
...           separator=


*** Test Cases ***
Check Failure
    Check Start Error    ${LIBRARY_OUTPUT_XML}    ${MESSAGE}
