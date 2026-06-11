# 🚀FastAPI Gemini AI API

A simple REST API built with **FastAPI** that connects to **Google Gemini AI** and generates responses to user questions.

## Features

* FastAPI-based REST API
* Google Gemini AI integration
* API key authentication
* Environment variable configuration
* Clean project structure

---

## Project Structure

```text
project/
│
├── agent.py           # Gemini AI integration
├── main.py            # FastAPI application
├── requirements.txt   # Project dependencies
└── README.md
```

---

## Prerequisites

Before running the project, make sure you have:

* Python 3.9+
* Google Gemini API Key
* FastAPI API Key (custom authentication key)

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/fastapi-gemini-api.git

cd fastapi-gemini-api
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key

FASTAPI_API_KEY=your_fastapi_api_key
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Server will run at:

```text
http://127.0.0.1:8000
```

---

## API Endpoints

### Home Endpoint

**GET /**

Returns API status.

#### Response

```json
{
  "message": "API is running"
}
```

---

### Ask AI Endpoint

**POST /ask**

Generates an AI response using Google Gemini.

#### Headers

```http
x-api-key: your_fastapi_api_key
```

#### Request Body

```json
{
  "question": "What is Artificial Intelligence?"
}
```

#### Response

```json
{
  "response": "Artificial Intelligence (AI) is..."
}
```

---

## Example Using cURL

```bash
curl -X POST "http://127.0.0.1:8000/ask" \
-H "Content-Type: application/json" \
-H "x-api-key: your_fastapi_api_key" \
-d '{
  "question": "Explain FastAPI"
}'
```

---

## Example Using Python Requests

```python
import requests

url = "http://127.0.0.1:8000/ask"

headers = {
    "x-api-key": "your_fastapi_api_key"
}

data = {
    "question": "What is FastAPI?"
}

response = requests.post(
    url,
    json=data,
    headers=headers
)

print(response.json())
```

---

## Dependencies

```text
fastapi
uvicorn
python-dotenv
google-genai
pydantic
```

Install them using:

```bash
pip install fastapi uvicorn python-dotenv google-genai pydantic
```

---

## Security

This API uses header-based authentication.

Every request to the `/ask` endpoint must include:

```http
x-api-key: your_fastapi_api_key
```

Otherwise, the API will return:

```json
{
  "detail": "Unauthorized"
}
```

---

## License

This project is licensed under the MIT License.

---

## Author

Developed using FastAPI and Google Gemini AI.
