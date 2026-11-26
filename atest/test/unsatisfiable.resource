*** Variables ***
${OPERATIONS_WITHOUT_CASES}
...                            Schemathesis generated no test case for these operations:
...                            - GET /impossible: Cannot generate test data for query parameter 'limit'
...                            ${SPACE * 2}Schema:
...                            ${EMPTY}
...                            ${SPACE * 2}{
...                            ${SPACE * 6}"type": "integer",
...                            ${SPACE * 6}"minimum": 10,
...                            ${SPACE * 6}"maximum": 5
...                            ${SPACE * 2}}
...                            ${EMPTY}
...                            ${SPACE * 2}Nothing satisfies `minimum: 10` and `maximum: 5`
...                            - GET /unsendable: Schemathesis discarded every generated case, for example because a filter hook rejected it or a header value can not be sent over HTTP.
...                            - POST /protobuf: No supported serializers for media types: application/x-protobuf
...                            ${SPACE * 2}Check your schema or add custom serializers: https://schemathesis.readthedocs.io/en/stable/guides/custom-serializers/
...                            separator=\n
