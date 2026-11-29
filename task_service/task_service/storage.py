from typing import Dict, List
from uuid import UUID

from models import Review


class InMemoryStorage:
    def __init__(self) -> None:
        self._reviews: Dict[UUID, Review] = {}

    def add(self, review: Review) -> Review:
        self._reviews[review.id] = review
        return review

    def list(self) -> List[Review]:
        return list(self._reviews.values())

    def clear(self) -> None:
        self._reviews.clear()


storage = InMemoryStorage()