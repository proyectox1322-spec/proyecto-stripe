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

