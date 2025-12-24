from typing import Any, List
from fastapi import APIRouter, Depends, Body
from pydantic import BaseModel
from app.services.ai_service import AIService
from app.api import deps
from app.models.models import User

router = APIRouter()

class SummaryRequest(BaseModel):
    content: str

class RecommendationRequest(BaseModel):
    preferences: str

@router.post("/generate-summary")
async def generate_summary_endpoint(
    request: SummaryRequest,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Generate a summary for a given book content.
    """
    ai_service = AIService()
    summary = await ai_service.generate_summary(request.content)
    return {"summary": summary}

@router.get("/recommendations")
async def get_recommendations(
    preferences: str,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Get book recommendations based on user preferences.
    """
    ai_service = AIService()
    recommendations = await ai_service.get_recommendations(preferences)
    return {"recommendations": recommendations}
