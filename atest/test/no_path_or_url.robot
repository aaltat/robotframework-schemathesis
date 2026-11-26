*** Settings ***
Resource       runner.resource

Suite Setup    Run Suite    ${1}


*** Variables ***
${MESSAGE}
...           SchemathesisLibrary could not create test cases: Either 'url' or 'path' must be provided to
...           SchemathesisLibrary.


*** Test Cases ***
Check Failure
    Check Start Error    ${LIBRARY_OUTPUT_XML}    ${MESSAGE}
