import httpx
from app.core.config import settings
from typing import List, Optional

class AIService:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.AI_MODEL_NAME

    async def generate_summary(self, content: str) -> str:
        """
        Generates a summary for the given content using Llama3.
        """
        prompt = f"Please provide a concise summary of the following book content:\n\n{content}"
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=60.0 # Increased timeout for AI generation
                )
                response.raise_for_status()
                result = response.json()
                return result.get("response", "Summary generation failed.")
        except httpx.RequestError as e:
            print(f"Error communicating with AI service: {e}")
            return "Summary generation unavailable (Service Error)."
        except Exception as e:
             print(f"Unexpected error: {e}")
             return "Summary generation unavailable."

    async def get_recommendations(self, preferences: str) -> List[str]:
        """
        Generates book recommendations based on user preferences.
        Returns a list of book titles/descriptions.
        """
        prompt = f"Recommend 3 books for a user with the following preferences: {preferences}. Return only the list of books with a short reason, formatted as a numbered list."
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=60.0
                )
                response.raise_for_status()
                result = response.json()
                raw_text = result.get("response", "")
                # Simple split/processing (In a real app, I'd ask for JSON output)
                return raw_text
        except Exception as e:
            return f"Recommendations unavailable. Error: {str(e)}"
