from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.schemas import ReviewCreate, ReviewResponse
from app.services.review_service import ReviewService
from app.services.book_service import BookService
from app.api import deps
from app.models.models import User

router = APIRouter()

@router.post("/{book_id}/reviews", response_model=ReviewResponse)
async def create_review(
    *,
    db: AsyncSession = Depends(get_db),
    book_id: int,
    review_in: ReviewCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Create a review for a book.
    """
    # Check if book exists
    book_service = BookService(db)
    book = await book_service.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    review_service = ReviewService(db)
    review = await review_service.create_review(book_id, current_user.id, review_in)
    return review

@router.get("/{book_id}/reviews", response_model=List[ReviewResponse])
async def read_reviews(
    book_id: int,
    db: AsyncSession = Depends(get_db),
) -> Any:
    """
    Get reviews for a book.
    """
    review_service = ReviewService(db)
    reviews = await review_service.get_reviews_by_book(book_id)
    return reviews
