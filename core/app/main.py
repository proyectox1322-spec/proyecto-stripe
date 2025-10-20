from typing import Dict, List, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# settings con fallback
try:
    from core.app.config import settings
except ModuleNotFoundError:
    try:
        from app.config import settings  # type: ignore
    except ModuleNotFoundError:
        from .config import settings  # type: ignore

app = FastAPI(title="AutoAdFlow API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.CORS_ALLOWED_ORIGINS if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Memoria temporal (sustituir por DB en producción)
ORDERS: Dict[str, Dict] = {}
PAYMENTS: Dict[str, Dict] = {}

class OrderCreate(BaseModel):
    customer_email: Optional[str] = None
    items: List[str] = Field(default_factory=list)
    amount: int = Field(..., ge=100, description="Centavos (1.00 USD -> 100)")
    currency: Optional[str] = None
    metadata: Dict = Field(default_factory=dict)

@app.post("/orders")
def create_order(payload: OrderCreate):
    import uuid
    order_id = str(uuid.uuid4())
    currency = (payload.currency or "USD").upper()
    ORDERS[order_id] = {
        "id": order_id,
        "email": payload.customer_email,
        "items": payload.items,
        "amount": payload.amount,
        "currency": currency,
        "metadata": payload.metadata,
        "status": "pending",
    }
    return {
        "order_id": order_id,
        "status": "pending",
        "currency": currency,
        "amount": payload.amount,
        "amount_formatted": f"{payload.amount/100:.2f} {currency}",
    }

class CheckoutRequest(BaseModel):
    order_id: str
    success_url: Optional[str] = None
    cancel_url: Optional[str] = None

@app.post("/checkout")
def checkout(req: CheckoutRequest):
    order = ORDERS.get(req.order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    success_url = (
        req.success_url
        or f"{settings.BASE_URL}{settings.STRIPE_SUCCESS_PATH}?o={order['id']}"
    )
    cancel_url = (
        req.cancel_url
        or f"{settings.BASE_URL}{settings.STRIPE_CANCEL_PATH}?o={order['id']}"
    )

    # Import local para Stripe con fallback
    try:
        from core.app.billing_stripe import create_checkout_session  # type: ignore
    except ModuleNotFoundError:
        try:
            from app.billing_stripe import create_checkout_session  # type: ignore
        except ModuleNotFoundError:
            from .billing_stripe import create_checkout_session  # type: ignore

    url, session_id = create_checkout_session(
        order_id=order["id"],
        amount=order["amount"],
        currency=order["currency"],
        customer_email=order.get("email"),
        success_url=success_url,
        cancel_url=cancel_url,
        metadata=order.get("metadata", {}),
    )
    PAYMENTS[session_id] = {"order_id": order["id"], "status": "created"}
    return {"checkout_url": url, "session_id": session_id}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    order = ORDERS.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {
        **order,
        "amount_formatted": f"{order['amount']/100:.2f} {order['currency']}",
    }

# Montar webhooks con fallback y relativo
try:
    from core.app.webhooks import router as webhook_router  # type: ignore
except ModuleNotFoundError:
    try:
        from app.webhooks import router as webhook_router  # type: ignore
    except ModuleNotFoundError:
        from .webhooks import router as webhook_router  # type: ignore

app.include_router(webhook_router)