from .celery_app import celery
from .llm import LLMClient
from .publish import PublisherAdapter

@celery.task(name="generate_and_publish_campaign")
def generate_and_publish_campaign(user_id: int, publish_live: bool = False):
    # Mock user info - en producción leerías de DB
    user_info = {"company_name": "DemoCo", "industry":"retail", "country":"ES", "daily_budget":20}
    llm = LLMClient()
    campaign_json = llm.generate_campaign(user_info)
    publisher = PublisherAdapter()
    draft_ids = publisher.create_campaign_draft(campaign_json)
    return {"status":"generated","draft_ids":draft_ids}

# Helper to enqueue (celery signature)
def enqueue_generate_campaign(user_id: int):
    return generate_and_publish_campaign.delay(user_id)
