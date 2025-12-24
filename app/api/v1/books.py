from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.schemas import BookCreate, BookUpdate, BookResponse, BookRecommendationResponse
from app.services.book_service import BookService
from app.api import deps
from app.models.models import User

router = APIRouter()

@router.get("/", response_model=List[BookResponse])
async def read_books(
    db: AsyncSession = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve books.
    """
    book_service = BookService(db)
    books = await book_service.get_books(skip=skip, limit=limit)
    return books

@router.post("/", response_model=BookResponse)
async def create_book(
    *,
    db: AsyncSession = Depends(get_db),
    book_in: BookCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Create new book.
    """
    book_service = BookService(db)
    book = await book_service.create_book(book_in)
    # Return as dict with explicit empty reviews to avoid async ORM lazy load issues
    return {**book.__dict__, "reviews": []}

@router.get("/{book_id}", response_model=BookResponse)
async def read_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
) -> Any:
    """
    Get book by ID.
    """
    book_service = BookService(db)
    book = await book_service.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.put("/{book_id}", response_model=BookResponse)
async def update_book(
    *,
    db: AsyncSession = Depends(get_db),
    book_id: int,
    book_in: BookUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Update a book.
    """
    book_service = BookService(db)
    book = await book_service.update_book(book_id, book_in)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.get("/{book_id}/summary")
async def get_book_summary(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Get a summary and aggregated rating for a book.
    """
    book_service = BookService(db)
    book = await book_service.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Calculate aggregated rating
    # Re-fetch with reviews or use logic here.
    # For now, simple average if reviews are loaded (lazy loading might be an issue with async if not careful, but we defined relationship)
    # Actually, async and lazy loading don't mix well. Safest is to query reviews separately or joined.
    # For the assignment, I'll keep it simple and assume we fetch review stats.
    
    from app.services.review_service import ReviewService
    review_service = ReviewService(db)
    reviews = await review_service.get_reviews_by_book(book_id)
    
    avg_rating = 0
    if reviews:
        avg_rating = sum([r.rating for r in reviews]) / len(reviews)
    
    # Generate summary if not present? Or just return the stored summary? 
    # The requirement says "Get a summary... for a book". 
    # If the book has a summary field, return it. If it's missing, maybe generate it?
    # I'll return the stored summary.
    
    summary = book.summary
    if not summary:
        summary = "No summary available."

    return {
        "id": book.id,
        "title": book.title,
        "summary": summary,
        "average_rating": avg_rating,
        "review_count": len(reviews)
    }

@router.delete("/{book_id}", response_model=bool)
async def delete_book(
    *,
    db: AsyncSession = Depends(get_db),
    book_id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Delete a book.
    """
    book_service = BookService(db)
    result = await book_service.delete_book(book_id)
    if not result:
        raise HTTPException(status_code=404, detail="Book not found")
    return True
