class PublisherAdapter:
    def __init__(self):
        # Preparar tokens para Meta/Google si están configurados
        pass

    def create_campaign_draft(self, campaign_json):
        # Simula creación de borradores
        return {"meta_draft_id":"meta_123", "google_draft_id":"gads_456"}

    def promote_to_live(self, draft_id):
        # Promover borrador a live (verificar presupuesto)
        return True
