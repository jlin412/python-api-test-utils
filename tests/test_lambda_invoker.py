import io
import json
import boto3
from botocore.stub import Stubber
from botocore.response import StreamingBody
from src.lambda_invoker import invoke_lambda

def _streaming_body_from_dict(d: dict) -> StreamingBody:
    raw = json.dumps(d).encode("utf-8")
    return StreamingBody(io.BytesIO(raw), len(raw))

def test_invoke_lambda_with_stubber():
    client = boto3.client("lambda", region_name="us-east-1")
    stubber = Stubber(client)
    expected_params = {
        "FunctionName": "test-function",
        "InvocationType": "RequestResponse",
        "Payload": json.dumps({"key": "value"}).encode("utf-8"),
    }
    stubber.add_response(
        "invoke",
        {
            "StatusCode": 200,
            "ExecutedVersion": "$LATEST",
            "Payload": _streaming_body_from_dict({"result": "ok"}),
        },
        expected_params,
    )
    stubber.activate()
    try:
        result = invoke_lambda("test-function", {"key": "value"}, client=client)
        assert result == {"result": "ok"}
    finally:
        stubber.deactivate()
