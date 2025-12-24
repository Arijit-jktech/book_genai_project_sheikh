from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.models import Review
from app.schemas.schemas import ReviewCreate
from typing import List

class ReviewService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_review(self, book_id: int, user_id: int, review: ReviewCreate) -> Review:
        db_review = Review(
            book_id=book_id,
            user_id=user_id,
            review_text=review.review_text,
            rating=review.rating
        )
        self.db.add(db_review)
        await self.db.commit()
        await self.db.refresh(db_review)
        return db_review

    async def get_reviews_by_book(self, book_id: int) -> List[Review]:
        result = await self.db.execute(select(Review).where(Review.book_id == book_id))
        return result.scalars().all()
