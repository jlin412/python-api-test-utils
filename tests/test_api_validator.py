from types import SimpleNamespace
from src.api_validator import validate_status_code

def test_public_api_mock(monkeypatch):
    fake_resp = SimpleNamespace(
        status_code=200,
        json=lambda: {"url": "https://example.com/get"}
    )
    def fake_get(url, timeout=None):
        return fake_resp
    import requests
    monkeypatch.setattr(requests, "get", fake_get)
    data = validate_status_code("https://example.com/get")
    assert data["url"] == "https://example.com/get"
