from fastapi import APIRouter
from app.api.v1 import auth, books, reviews

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(books.router, prefix="/books", tags=["books"])
api_router.include_router(reviews.router, prefix="/books", tags=["reviews"])
from app.api.v1 import ai
api_router.include_router(ai.router, tags=["ai"])
