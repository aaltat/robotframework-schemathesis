*** Settings ***
Library    SchemathesisLibrary
...            url=http://127.0.0.1:1/openapi.json


*** Test Cases ***
Own Test
    Log    A suite without a template keeps its own tests
