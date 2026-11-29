import asyncio
import logging
from pathlib import Path

import httpx

from config import (
    FAILED_WEBHOOKS_LOG,
    MAX_RETRIES,
    NOTIFICATION_URL,
    REQUEST_TIMEOUT,
    RETRY_BASE_DELAY,
)
from models import Review, WebhookPayload

logger = logging.getLogger("review_service.webhook")


async def send_review_created(review: Review) -> bool:
    payload = WebhookPayload(payload=review).model_dump(mode="json")

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
                r = await client.post(NOTIFICATION_URL, json=payload)
                if r.status_code == 200:
                    logger.info("Webhook delivered for review %s", review.id)
                    return True
                logger.warning("Attempt %s: status %s", attempt, r.status_code)
        except Exception as exc:
            logger.warning("Attempt %s error: %s", attempt, exc)

        await asyncio.sleep(RETRY_BASE_DELAY * 2 ** (attempt - 1))

    Path(FAILED_WEBHOOKS_LOG).parent.mkdir(parents=True, exist_ok=True)
    with open(FAILED_WEBHOOKS_LOG, "a", encoding="utf-8") as f:
        f.write(f"{review.id}\t{review.model_dump_json()}\n")
    logger.error("Webhook permanently failed for review %s", review.id)
    return False