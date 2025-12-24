from pydantic import BaseModel
from typing import Optional, List

# User Schemas
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    role: str

    class Config:
        from_attributes = True

# Review Schemas
class ReviewBase(BaseModel):
    review_text: str
    rating: int

class ReviewCreate(ReviewBase):
    pass

class ReviewResponse(ReviewBase):
    id: int
    book_id: int
    user_id: int

    class Config:
        from_attributes = True

# Book Schemas
class BookBase(BaseModel):
    title: str
    author: str
    genre: str
    year_published: int
    summary: Optional[str] = None

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    genre: Optional[str] = None
    year_published: Optional[int] = None
    summary: Optional[str] = None

class BookResponse(BookBase):
    id: int
    reviews: List[ReviewResponse] = []

    class Config:
        from_attributes = True

class BookCreateResponse(BookBase):
    id: int
    # No reviews field on creation
    
    class Config:
        from_attributes = True

class BookRecommendationResponse(BaseModel):
    id: int
    title: str
    author: str
    summary: Optional[str] = None
    reason: Optional[str] = "Recommended based on your preferences."

    class Config:
        from_attributes = True
