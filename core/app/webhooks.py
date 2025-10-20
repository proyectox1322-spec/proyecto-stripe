from fastapi import APIRouter, Request, HTTPException
import stripe

try:
    from core.app.config import settings
except ModuleNotFoundError:
    try:
        from app.config import settings  # type: ignore
    except ModuleNotFoundError:
        from .config import settings  # type: ignore

# Import de memoria compartida desde main con fallback
try:
    from core.app.main import ORDERS, PAYMENTS  # type: ignore
except ModuleNotFoundError:
    try:
        from app.main import ORDERS, PAYMENTS  # type: ignore
    except ModuleNotFoundError:
        from .main import ORDERS, PAYMENTS  # type: ignore

router = APIRouter(prefix="/webhooks", tags=["webhooks"])

@router.post("/stripe")
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")
    if not sig_header:
        raise HTTPException(status_code=400, detail="Falta stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload=payload,
            sig_header=sig_header,
            secret=settings.STRIPE_WEBHOOK_SECRET,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Webhook inválido: {e}")

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        session_id = session.get("id")
        metadata = session.get("metadata", {}) or {}
        order_id = metadata.get("order_id")

        if session_id:
            PAYMENTS[session_id] = {"order_id": order_id, "status": "paid"}

        if order_id and order_id in ORDERS:
            ORDERS[order_id]["status"] = "paid"

    elif event["type"] == "payment_intent.payment_failed":
        intent = event["data"]["object"]
        intent_id = intent.get("id")
        if intent_id:
            PAYMENTS[intent_id] = {"order_id": None, "status": "failed"}

    return {"received": True}