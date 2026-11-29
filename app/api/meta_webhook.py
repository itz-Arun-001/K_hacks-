"""meta_webhook.py - WhatsApp Cloud API (Meta) webhook (Person 1).
Meta calls GET /webhook once to verify it, then POSTs every incoming message as JSON.
We run the same chain as webhook.py and send the reply back through the Graph API.
.env needs: WHATSAPP_VERIFY_TOKEN, WHATSAPP_ACCESS_TOKEN, WHATSAPP_PHONE_NUMBER_ID
"""
import os

import requests
from dotenv import load_dotenv
from fastapi import APIRouter, Depends, Request
from fastapi.responses import PlainTextResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.extractor import extract
from app.services.llm_analyzer import analyze_message
from app.services.risk_engine import evaluate_risk
from app.services.translator import build_reply

load_dotenv()
router = APIRouter()

GRAPH_URL = "https://graph.facebook.com/v23.0/{}/messages"
HELP = ("Please send the message, link, phone number or UPI ID you want me to check.\n"
        "Voice notes will be supported soon.")
ERROR = ("Sorry, I could not check this right now.\n"
         "Do NOT click links or send money.\n"
         "Lost money? Call 1930.")

seen_ids = set()        # Meta re-sends a message if we are slow; this stops double replies


def send_text(to, body):
    """Send a WhatsApp text through the Graph API. Returns True if Meta accepted it."""
    token = os.getenv("WHATSAPP_ACCESS_TOKEN", "")
    phone_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "")
    if not token or not phone_id:
        print("[meta] missing WHATSAPP_ACCESS_TOKEN or WHATSAPP_PHONE_NUMBER_ID in .env")
        return False
    r = requests.post(
        GRAPH_URL.format(phone_id),
        headers={"Authorization": f"Bearer {token}"},
        json={"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": body}},
        timeout=10,
    )
    if r.status_code != 200:
        print(f"[meta] send failed HTTP {r.status_code}: {r.text[:200]}")   # 190 = token expired
    return r.status_code == 200


def check(text, sender, db):
    """extract -> Gemini -> Arun's risk engine -> reply text. Never raises."""
    try:
        entities = extract(text)
        analysis = analyze_message(text)
        result = evaluate_risk(
            user_id=f"whatsapp:+{sender}",
            message_type="text",
            text=text,
            entities=entities,
            scam_tags={"scam_type": analysis["scam_type"],
                       "confidence": analysis["confidence"],
                       "tactics": analysis["tactics"]},
            db=db,
        )
        print(f"[meta] level={result['level']} score={result['score']} llm={analysis['source']}")
        return build_reply(result["level"], analysis)
    except Exception as e:
        print(f"[meta] ERROR: {e}")
        return ERROR


@router.get("/webhook")
def verify(request: Request):
    """Meta's one-time check when you click 'Verify and save' on the callback URL."""
    q = request.query_params
    expected = os.getenv("WHATSAPP_VERIFY_TOKEN", "")
    if expected and q.get("hub.mode") == "subscribe" and q.get("hub.verify_token") == expected:
        return PlainTextResponse(q.get("hub.challenge", ""))
    return PlainTextResponse("forbidden", status_code=403)


async def get_json(request: Request):
    try:
        return await request.json()
    except Exception:
        return {}


@router.post("/webhook")
def receive(data: dict = Depends(get_json), db: Session = Depends(get_db)):
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            for msg in change.get("value", {}).get("messages", []):   # 'statuses' are ignored
                mid = msg.get("id")
                if mid in seen_ids:
                    continue
                seen_ids.add(mid)
                if len(seen_ids) > 1000:
                    seen_ids.clear()
                sender = msg.get("from", "")
                if msg.get("type") != "text":
                    send_text(sender, HELP)
                    continue
                text = msg["text"]["body"].strip()
                print(f"[meta] From {sender}: {text[:80]}")
                send_text(sender, check(text, sender, db) if text else HELP)
    return {"status": "ok"}      # Meta only needs a 200
