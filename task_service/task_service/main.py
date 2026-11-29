import logging

from fastapi import BackgroundTasks, FastAPI

from models import Review, ReviewCreate
from storage import storage
from webhook import send_review_created

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Review Service", version="1.0.0")


@app.post("/api/reviews", response_model=Review, status_code=201)
async def create_review(payload: ReviewCreate, background: BackgroundTasks):
    review = Review.from_create(payload)
    storage.add(review)
    background.add_task(send_review_created, review)
    return review


@app.get("/api/reviews", response_model=list[Review])
async def list_reviews():
    return storage.list()


@app.get("/health")
async def health():
    return {"status": "ok"}