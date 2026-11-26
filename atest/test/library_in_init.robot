*** Settings ***
Resource       runner.resource

Suite Setup    Run Suite


*** Test Cases ***
Library In Init File Logs No Errors
    Check Suite Has No Errors    ${LIBRARY_OUTPUT_XML}
