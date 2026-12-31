from pathlib import Path
import sys
import types

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

# Stub ai_service before importing app so tests run offline without external API keys.
ai_stub = types.ModuleType("ai_service")
ai_stub.summarize_text = lambda text: {"summary": "stub"}
sys.modules.setdefault("ai_service", ai_stub)

from app import app


def test_short_text_returns_400():
    client = app.test_client()
    resp = client.post("/api/review", json={"text": "hi"})
    assert resp.status_code == 400
    assert "too short" in resp.get_json()["error"].lower()


def test_missing_text_returns_400():
    client = app.test_client()
    resp = client.post("/api/review", json={})
    assert resp.status_code == 400
    assert "too short" in resp.get_json()["error"].lower()


def test_empty_body_returns_400():
    client = app.test_client()
    resp = client.post("/api/review")
    assert resp.status_code == 400
    assert "too short" in resp.get_json()["error"].lower()


def test_non_string_text_returns_400():
    client = app.test_client()
    resp = client.post("/api/review", json={"text": None})
    assert resp.status_code == 400
    assert "too short" in resp.get_json()["error"].lower()
