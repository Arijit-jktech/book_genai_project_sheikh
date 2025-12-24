# Intelligent Book Management System

A modular, intelligent book management system built with Python (FastAPI), PostgreSQL, and Llama3 (via Ollama).

## Features
- **Book Management**: CRUD operations for books.
- **Review System**: Add and retrieve reviews for books.
- **AI Integration**:
    - **Summarization**: Generate summaries for book content using local Llama3.
    - **Recommendations**: Get book recommendations based on user preferences.
    - **Aggregation**: Get summaries and aggregated ratings.
- **Authentication**: JWT-based secure authentication.
- **Async Architecture**: Built with `sqlalchemy[asyncio]` and `asyncpg`.
- **Dockerized**: Easy deployment with Docker Compose.

## Prerequisites
- Docker & Docker Compose
- Python 3.10+ (for local development)
- [Ollama](https://ollama.com/) with Llama3 model (`ollama run llama3`) - *Required for AI features*

## Quick Start (Docker)

1.  **Clone the repository**
2.  **Start the services**:
    ```bash
    docker-compose up --build
    ```
3.  **Access the API**:
    - Open `http://localhost:8000/docs` for the interactive Swagger UI.

## Local Development Setup

1.  **Create virtual environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run Database**:
    - Ensure you have a Postgres instance running or use Docker for DB only:
      ```bash
      docker-compose up -d db
      ```
4.  **Run Application**:
    ```bash
    uvicorn app.main:app --reload
    ```

## Usage Flow

1.  **Register a User**:
    - `POST /api/v1/auth/register`
    - Returns user details.
2.  **Login**:
    - `POST /api/v1/auth/login`
    - Returns JWT Token.
    - **Authorize** in Swagger UI with the token (click the lock icon).
3.  **Manage Books**:
    - `POST /api/v1/books/` to add a book.
    - `GET /api/v1/books/` to list books.
4.  **Reviews**:
    - `POST /api/v1/books/{id}/reviews` to add a review.
5.  **AI Features**:
    - `POST /api/v1/generate-summary` to generate summary for raw text.
    - `GET /recommendations` to get recommendations.
    - `GET /api/v1/books/{id}/summary` to get book details with generated/stored summary and rating.

## Testing

Run unit tests:
```bash
pytest
```
(Requires `aiosqlite` installed as per requirements.txt)

## Architecture
- **API**: FastAPI (v1)
- **DB**: PostgreSQL (Async)
- **ORM**: SQLAlchemy
- **AI**: Ollama bridge (Llama3)
- **Container**: Docker
