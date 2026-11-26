*** Settings ***
Resource       runner.resource

Suite Setup    Run Suite    ${1}


*** Variables ***
${MESSAGE}
...           SchemathesisLibrary could not create test cases: No test cases were generated: the schema
...           contains no operations. Check the [[project.operations]] filters in schemathesis.toml and the filter
...           hooks given with the hook argument.


*** Test Cases ***
Check Failure
    Check Start Error    ${LIBRARY_OUTPUT_XML}    ${MESSAGE}
