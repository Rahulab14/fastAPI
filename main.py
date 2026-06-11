import os
from dotenv import load_dotenv

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from agent import ask_ai

# Load environment variables
load_dotenv()

# Read FastAPI API key
API_KEY = os.getenv("FASTAPI_API_KEY")

# Create FastAPI app
app = FastAPI()

# Request schema
class Question(BaseModel):
    question: str

# Home route
@app.get("/")
def home():
    return {"message": "API is running"}

# AI route
@app.post("/ask")
def ask(
    data: Question,
    x_api_key: str = Header(...)
):

    # Authentication check
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    # Generate response
    response = ask_ai(data.question)

    return {
        "response": response
    }