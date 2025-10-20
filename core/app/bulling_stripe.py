from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    ENV: str = os.getenv("ENV", "dev")
    BASE_URL: str = os.getenv("BASE_URL", "http://localhost:3000")
    CORS_ALLOWED_ORIGINS: list[str] = os.getenv("CORS_ALLOWED_ORIGINS", "*").split(",")

    STRIPE_SECRET_KEY: str = os.getenv("STRIPE_SECRET_KEY", "")
    STRIPE_WEBHOOK_SECRET: str = os.getenv("STRIPE_WEBHOOK_SECRET", "")
    STRIPE_SUCCESS_PATH: str = os.getenv("STRIPE_SUCCESS_PATH", "/checkout/success")
    STRIPE_CANCEL_PATH: str = os.getenv("STRIPE_CANCEL_PATH", "/checkout/cancel")

settings = Settings()
import stripe
from typing import Tuple

try:
    from core.app.config import settings
except ModuleNotFoundError:
    try:
        from app.config import settings  # type: ignore
    except ModuleNotFoundError:
        from .config import settings  # type: ignore

if not settings.STRIPE_SECRET_KEY:
    raise RuntimeError("STRIPE_SECRET_KEY no configurado en .env")

stripe.api_key = settings.STRIPE_SECRET_KEY

def create_checkout_session(
    order_id: str,
    amount: int,
    currency: str,
    customer_email: str | None,
    success_url: str,
    cancel_url: str,
    metadata: dict | None = None,
) -> Tuple[str, str]:
    """
    Crea una sesión de Stripe Checkout y devuelve (url, session_id).
    amount en centavos (100 = 1.00 USD)
    """
    session = stripe.checkout.Session.create(
        mode="payment",
        success_url=success_url,
        cancel_url=cancel_url,
        payment_method_types=["card"],
        customer_email=customer_email,
        metadata={"order_id": order_id, **(metadata or {})},
        line_items=[
            {
                "price_data": {
                    "currency": currency.lower(),
                    "product_data": {"name": f"Order {order_id}"},
                    "unit_amount": amount,
                },
                "quantity": 1,
            }
        ],
    )
    return session.url, session.id
