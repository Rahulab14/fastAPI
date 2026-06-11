import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# AI function
def ask_ai(question):

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=question
    )

    return response.text