*** Settings ***
Library      os_wrapper.py
Library      TestSuiteChecker.py
Variables    variables.py
Resource     libs.resource


*** Variables ***
${LIBRARY_OUTPUT_XML}    ${None}


*** Keywords ***
Run Suite
    [Documentation]    Runs the library suite from ``cwd``, where ``schemathesis.toml`` is discovered.
    ...    The default is the library suite directory. ``rc=${None}`` skips checking the return code,
    ...    which is the number of failed tests.
    [Arguments]    ${rc: int | None}=0    @{options}    ${cwd}=${None}
    ${library_suite} =    Get Suite Path    ${SUITE_SOURCE}
    ${cwd} =    Evaluate    $cwd or str(pathlib.Path($library_suite).parent)    modules=pathlib
    ${library_output_dir} =    Get Suite Output Path    ${SUITE_SOURCE}    ${LIBRARY_OUTPUT_DIR_BASE}
    Log    ${LIBRARY_PYTHON_PATH}
    Log    ${library_output_dir}
    VAR    @{args} =
    ...    run
    ...    robot
    ...    --loglevel
    ...    DEBUG:INFO
    ...    --pythonpath
    ...    ${LIBRARY_PYTHON_PATH}
    ...    --outputdir
    ...    ${library_output_dir}
    ...    --log
    ...    None
    ...    --report
    ...    None
    ...    @{options}
    ...    ${library_suite}
    ${result} =    Run Process    uv    @{args}    cwd=${cwd}
    Log    ${result.stdout}
    Log    ${result.stderr}
    IF    $rc is not None
        Should Be Equal As Integers    ${result.rc}    ${rc}
    END
    VAR    @{rebot_args} =
    ...    uv
    ...    run
    ...    rebot
    ...    --log
    ...    ${library_output_dir}/log.html
    ...    --report
    ...    ${library_output_dir}/report.html
    ...    ${library_output_dir}${/}output.xml
    ${result} =    Run Process    @{rebot_args}    cwd=${LIBRARY_PYTHON_PATH}
    Log    ${result.stdout}
    Log    ${result.stderr}
    Should Be True    ${result.rc < 251}
    VAR    ${LIBRARY_OUTPUT_XML} =    ${library_output_dir}/output.xml    scope=SUITE
