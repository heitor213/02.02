from fastapi import FastAPI

from logger import logger
from models import WebhookBody

app = FastAPI(title="Notification Service", version="1.0.0")


@app.post("/api/webhooks/review_created")
async def review_created(body: WebhookBody):
    logger.info(
        "REVIEW_CREATED | id=%s | user=%s | item=%s | rating=%s | text=%r",
        body.payload.id,
        body.payload.user_id,
        body.payload.item_id,
        body.payload.rating,
        body.payload.text,
    )
    return {"status": "received"}


@app.get("/health")
async def health():
    return {"status": "ok"}