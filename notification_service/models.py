from datetime import datetime
from pydantic import BaseModel

class ReviewPayload(BaseModel):
    id: str
    user_id: int
    item_id: int
    rating: int
    text: str
    created_at: datetime

class WebhookBody(BaseModel):
    event: str
    payload: ReviewPayload