import os
import time
import logging
from datetime import datetime

from dotenv import load_dotenv

from fastapi import (
    FastAPI,
    Header,
    HTTPException,
    Request
)

from fastapi.responses import JSONResponse

from pydantic import BaseModel, Field

from agent import ask_ai

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("FASTAPI_API_KEY")

if not API_KEY:
    raise ValueError("FASTAPI_API_KEY missing in .env")

# --------------------------------------------------
# Logging
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# --------------------------------------------------
# FastAPI App
# --------------------------------------------------

app = FastAPI(
    title="Gemini AI API",
    description="FastAPI + Gemini AI Backend",
    version="2.0.0"
)

# --------------------------------------------------
# Middleware
# --------------------------------------------------

@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.time()

    response = await call_next(request)

    process_time = round(
        time.time() - start_time,
        3
    )

    logger.info(
        f"{request.method} {request.url.path} "
        f"| Status: {response.status_code} "
        f"| Time: {process_time}s"
    )

    return response


# --------------------------------------------------
# Request Models
# --------------------------------------------------

class QuestionRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        max_length=5000
    )

    model: str = Field(
        default="gemini-2.0-flash"
    )

    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2
    )

    system_prompt: str | None = None


# --------------------------------------------------
# Home Route
# --------------------------------------------------

@app.get("/")
async def home():

    return {
        "message": "Gemini AI API Running",
        "version": "2.0.0",
        "status": "healthy",
        "timestamp": datetime.utcnow()
    }


# --------------------------------------------------
# Health Check
# --------------------------------------------------

@app.get("/health")

async def health():

    return {
        "status": "healthy",
        "service": "Gemini AI API",
        "time": datetime.utcnow()
    }


# --------------------------------------------------
# AI Endpoint
# --------------------------------------------------

@app.post("/ask")

async def ask(
    data: QuestionRequest,
    x_api_key: str = Header(...)
):

    # Authentication
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    result = await ask_ai(
        question=data.question,
        model=data.model,
        temperature=data.temperature,
        system_prompt=data.system_prompt
    )

    if not result["success"]:
        raise HTTPException(
            status_code=500,
            detail=result["error"]
        )

    return {
        "success": True,
        "timestamp": datetime.utcnow(),
        "data": result
    }


# --------------------------------------------------
# Global Exception Handler
# --------------------------------------------------

@app.exception_handler(Exception)

async def global_exception_handler(
    request: Request,
    exc: Exception
):

    logger.error(str(exc))

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal Server Error"
        }
    )