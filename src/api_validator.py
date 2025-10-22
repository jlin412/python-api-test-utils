from typing import Any, Dict, Optional
import requests

def validate_status_code(url: str, expected_status: int = 200, timeout: Optional[float] = 10.0) -> Dict[str, Any]:
    resp = requests.get(url, timeout=timeout)
    if resp.status_code != expected_status:
        raise AssertionError(f"Expected {expected_status}, got {resp.status_code} for {url}")
    try:
        return resp.json()
    except ValueError:
        return {}
