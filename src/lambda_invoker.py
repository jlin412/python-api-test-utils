import json
from typing import Any, Dict, Optional
import boto3

def invoke_lambda(function_name: str, payload: Dict[str, Any], client: Optional[Any] = None):
    if client is None:
        client = boto3.client("lambda")
    response = client.invoke(
        FunctionName=function_name,
        InvocationType="RequestResponse",
        Payload=json.dumps(payload).encode("utf-8"),
    )
    body_bytes = response["Payload"].read()
    return json.loads(body_bytes.decode("utf-8")) if body_bytes else {}
