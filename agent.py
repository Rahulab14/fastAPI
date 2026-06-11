import os
import logging
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)


async def ask_ai(
    question: str,
    model: str = "gemini-2.0-flash",
    temperature: float = 0.7,
    system_prompt: str = None
):
    """
    Generate AI response using Gemini.
    """

    try:
        contents = question

        if system_prompt:
            contents = f"""
System Instructions:
{system_prompt}

User Question:
{question}
"""

        response = client.models.generate_content(
            model=model,
            contents=contents,
            config=types.GenerateContentConfig(
                temperature=temperature
            )
        )

        logger.info("Gemini response generated successfully")

        return {
            "success": True,
            "model": model,
            "response": response.text
        }

    except Exception as e:
        logger.error(f"Gemini Error: {str(e)}")

        return {
            "success": False,
            "error": str(e)
        }