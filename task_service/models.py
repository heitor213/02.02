from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    user_id: int = Field(..., description="ID пользователя")
    item_id: int = Field(..., description="ID товара или курса")
    rating: int = Field(..., ge=1, le=5, description="Оценка от 1 до 5")
    text: str = Field(..., min_length=10, max_length=2000, description="Текст отзыва")


class Review(BaseModel):
    id: UUID
    user_id: int
    item_id: int
    rating: int
    text: str
    created_at: datetime

    @classmethod
    def from_create(cls, data: ReviewCreate) -> "Review":
        return cls(
            id=uuid4(),
            user_id=data.user_id,
            item_id=data.item_id,
            rating=data.rating,
            text=data.text,
            created_at=datetime.utcnow(),
        )


class WebhookPayload(BaseModel):
    event: str = "review_created"
    payload: Review