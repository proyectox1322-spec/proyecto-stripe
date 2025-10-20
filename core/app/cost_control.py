import os
import redis
r = redis.from_url(os.getenv("REDIS_URL", "redis://redis:6379/0"))

def reserve_budget(account_id: str, amount_usd: float) -> bool:
    # Simplificado: comprobar y restar presupuesto (mock)
    key = f"budget:{account_id}"
    current = r.get(key)
    if current is None:
        r.set(key, 1000)
        current = b'1000'
    current_val = float(current)
    if current_val >= amount_usd:
        r.set(key, str(current_val - amount_usd))
        return True
    return False
