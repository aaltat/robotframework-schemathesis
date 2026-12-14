*** Settings ***
Resource          runner.resource
Resource          all_cases.resource

Suite Setup       Set Configuration File And Run Suite
Suite Teardown    Remove Directory    ${CONFIG_DIR}    recursive=True


*** Variables ***
${CONFIG_DIR}    ${OUTPUT_DIR}${/}config_file_auth


*** Test Cases ***
Auth Argument Wins Over Auth In Configuration File
    # max-examples from the file proves that the file was read
    ${test_description} =    Get All Cases Test Description    3
    Check Suite    ${LIBRARY_OUTPUT_XML}    ${test_description}


*** Keywords ***
Set Configuration File And Run Suite
    Create File    ${CONFIG_DIR}${/}schemathesis.toml
    ...    auth.basic = { username = "tomluser", password = "tomlpass" }\ngeneration.max-examples = 3\ngeneration.mode = "positive"\n
    Run Suite    cwd=${CONFIG_DIR}
