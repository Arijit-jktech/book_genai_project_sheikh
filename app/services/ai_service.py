import httpx
from app.core.config import settings
from app.core.logging import logger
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
                logger.info(f"Generating summary with model {self.model}")
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {
                             "num_ctx": 2048,
                             "temperature": 0.5
                        }
                    },
                    timeout=60.0 
                )
                response.raise_for_status()
                result = response.json()
                return result.get("response", "Summary generation failed or returned empty.")
        except httpx.RequestError as e:
            logger.error(f"Error communicating with AI service: {e}")
            return "Summary generation unavailable (Service Error)."
        except Exception as e:
             logger.error(f"Unexpected error in generate_summary: {e}")
             return "Summary generation unavailable."

    async def get_recommendations(self, preferences: str) -> List[str]:
        """
        Generates book recommendations based on user preferences.
        """
        # Improved prompt for structured output
        prompt = (
            f"Recommend 3 books for a user with the following preferences: {preferences}. "
            "Return ONLY a valid JSON list of strings, where each string is 'Title by Author'. "
            "Do not include any other text."
        )
        
        try:
            async with httpx.AsyncClient() as client:
                logger.info(f"Fetching recommendations for preferences: {preferences}")
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "format": "json", # Request JSON format from Ollama
                        "options": {
                             "temperature": 0.7
                        }
                    },
                    timeout=60.0
                )
                response.raise_for_status()
                result = response.json()
                # Parse JSON if model supports it, otherwise fallback
                # For Llama3 with format="json", response should be parseable
                import json
                try:
                    raw_text = result.get("response", "")
                    data = json.loads(raw_text)
                    if isinstance(data, list):
                        return data
                    elif isinstance(data, dict) and "books" in data:
                        return data["books"]
                    else:
                        return [raw_text] # Fallback
                except json.JSONDecodeError:
                    return [result.get("response", "No recommendations found.")]
                    
        except Exception as e:
            logger.error(f"Error in get_recommendations: {e}")
            return [f"Recommendations unavailable. Error: {str(e)}"]
