from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from sqlalchemy.orm import selectinload
from app.models.models import Book
from app.schemas.schemas import BookCreate, BookUpdate
from typing import List, Optional

class BookService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_books(self, skip: int = 0, limit: int = 100) -> List[Book]:
        result = await self.db.execute(select(Book).options(selectinload(Book.reviews)).offset(skip).limit(limit))
        return result.scalars().all()

    async def get_book(self, book_id: int) -> Optional[Book]:
        result = await self.db.execute(select(Book).options(selectinload(Book.reviews)).where(Book.id == book_id))
        return result.scalars().first()

    async def create_book(self, book: BookCreate) -> Book:
        db_book = Book(**book.model_dump())
        self.db.add(db_book)
        await self.db.commit()
        await self.db.refresh(db_book)
        return db_book

    async def update_book(self, book_id: int, book_update: BookUpdate) -> Optional[Book]:
        db_book = await self.get_book(book_id)
        if not db_book:
            return None
        
        update_data = book_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_book, key, value)
        
        self.db.add(db_book)
        await self.db.commit()
        
        # Return reload with reviews
        result = await self.db.execute(select(Book).options(selectinload(Book.reviews)).where(Book.id == db_book.id))
        return result.scalars().first()

    async def delete_book(self, book_id: int) -> bool:
        db_book = await self.get_book(book_id)
        if not db_book:
            return False
        
        await self.db.delete(db_book)
        await self.db.commit()
        return True
