"""Run from the repo root:  python -m pytest tests/test_meta_webhook.py
Fake Gemini, fake risk engine and fake Meta, so no key, internet or database is needed."""
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api import meta_webhook as mw
from app.database import get_db

app = FastAPI()
app.include_router(mw.router)
app.dependency_overrides[get_db] = lambda: None
client = TestClient(app)

ANALYSIS = {"scam_type": "fake_kyc", "confidence": 0.9, "impersonated_org": "SBI",
            "tactics": ["urgency"], "explanation": "Fake.", "language": "en", "source": "gemini"}


def payload(msg_id, text=None, mtype="text", sender="919999999999"):
    msg = {"from": sender, "id": msg_id, "type": mtype}
    if text is not None:
        msg["text"] = {"body": text}
    return {"entry": [{"changes": [{"value": {"messages": [msg]}}]}]}


def fakes(monkeypatch):
    sent = []
    monkeypatch.setattr(mw, "send_text", lambda to, body: sent.append((to, body)) or True)
    monkeypatch.setattr(mw, "analyze_message", lambda text: ANALYSIS)
    monkeypatch.setattr(mw, "evaluate_risk",
                        lambda **kw: {"score": 0.9, "level": "high", "reasons": []})
    return sent


def test_verification_ok_and_wrong_token(monkeypatch):
    monkeypatch.setenv("WHATSAPP_VERIFY_TOKEN", "secret123")
    ok = client.get("/webhook", params={"hub.mode": "subscribe", "hub.verify_token": "secret123",
                                        "hub.challenge": "4242"})
    assert ok.status_code == 200 and ok.text == "4242"
    bad = client.get("/webhook", params={"hub.mode": "subscribe", "hub.verify_token": "nope",
                                         "hub.challenge": "4242"})
    assert bad.status_code == 403


def test_scam_message_gets_reply(monkeypatch):
    sent = fakes(monkeypatch)
    r = client.post("/webhook", json=payload("m1", "SBI KYC blocked http://sbi-kyc.xyz"))
    assert r.status_code == 200
    assert sent[0][0] == "919999999999" and "DANGER" in sent[0][1] and "1930" in sent[0][1]


def test_duplicate_message_is_ignored(monkeypatch):
    sent = fakes(monkeypatch)
    client.post("/webhook", json=payload("dup1", "hello"))
    client.post("/webhook", json=payload("dup1", "hello"))
    assert len(sent) == 1


def test_status_update_is_ignored(monkeypatch):
    sent = fakes(monkeypatch)
    r = client.post("/webhook", json={"entry": [{"changes": [{"value": {"statuses": [{"id": "x"}]}}]}]})
    assert r.status_code == 200 and sent == []


def test_voice_note_gets_help(monkeypatch):
    sent = fakes(monkeypatch)
    client.post("/webhook", json=payload("a1", mtype="audio"))
    assert "Please send the message" in sent[0][1]


def test_engine_crash_still_replies(monkeypatch):
    sent = fakes(monkeypatch)

    def boom(**kw):
        raise RuntimeError("db down")
    monkeypatch.setattr(mw, "evaluate_risk", boom)
    client.post("/webhook", json=payload("c1", "anything"))
    assert "Do NOT click" in sent[0][1]


def test_send_text_calls_graph_api(monkeypatch):
    monkeypatch.setenv("WHATSAPP_ACCESS_TOKEN", "tok")
    monkeypatch.setenv("WHATSAPP_PHONE_NUMBER_ID", "123")
    seen = {}

    class R:
        status_code = 200
        text = ""

    def fake_post(url, headers, json, timeout):
        seen.update(url=url, headers=headers, json=json)
        return R()
    monkeypatch.setattr(mw.requests, "post", fake_post)
    assert mw.send_text("9199", "hi") is True
    assert seen["url"].endswith("/123/messages")
    assert seen["headers"]["Authorization"] == "Bearer tok"
    assert seen["json"]["to"] == "9199" and seen["json"]["text"]["body"] == "hi"
