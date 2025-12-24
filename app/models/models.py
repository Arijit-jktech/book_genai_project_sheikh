from sqlalchemy import Column, Integer, String, Text, ForeignKey, Numeric
from sqlalchemy.orm import relationship, Mapped, mapped_column
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String, default="user") # 'admin' or 'user'

    reviews = relationship("Review", back_populates="user")

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, index=True)
    author: Mapped[str] = mapped_column(String, index=True)
    genre: Mapped[str] = mapped_column(String, index=True)
    year_published: Mapped[int] = mapped_column(Integer)
    summary: Mapped[str] = mapped_column(Text, nullable=True)

    reviews = relationship("Review", back_populates="book", cascade="all, delete-orphan", lazy="selectin")

class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    book_id: Mapped[int] = mapped_column(Integer, ForeignKey("books.id"))
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    review_text: Mapped[str] = mapped_column(Text)
    rating: Mapped[int] = mapped_column(Integer)

    book = relationship("Book", back_populates="reviews")
    user = relationship("User", back_populates="reviews")
