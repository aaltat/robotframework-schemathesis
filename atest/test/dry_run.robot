*** Settings ***
Resource       runner.resource

Suite Setup    Run Suite    ${1}    --dryrun


*** Variables ***
${MESSAGE}
...           SchemathesisLibrary could not create test cases: Could not load the schema from
...           http://127.0.0.1:1/openapi.json: Connection failed\nFailed to establish a new connection: [Errno 111]
...           Connection refused


*** Test Cases ***
Schema That Can Not Be Loaded Fails The Template Test
    Check Start Error    ${LIBRARY_OUTPUT_XML}    ${MESSAGE}
