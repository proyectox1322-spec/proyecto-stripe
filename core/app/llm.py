import os
# Nota: este es un wrapper simplificado. Ajusta según el cliente OpenAI que uses.
class LLMClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")

    def generate_campaign(self, payload: dict) -> dict:
        # Aquí llamarías a OpenAI y parsearías JSON. Por ahora devolvemos un mock.
        return {
            "headline": "Oferta demo",
            "primary_text": "Texto generado automáticamente",
            "creative_ideas": ["Idea 1", "Idea 2"],
            "posting_schedule": [{"date":"2025-10-17","channel":"facebook","content":"Post 1"}],
            "ad_variations": [{"headline":"Var1","text":"Texto A"}],
            "KPIs_target": {"cpa":5.0,"ctr":2.0,"roas":4.0}
        }
