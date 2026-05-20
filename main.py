from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import httpx
import pybreaker

app = FastAPI()

STUDENT_ID = "BSCS 22079"

llm_breaker = pybreaker.CircuitBreaker(
    fail_max=3,
    reset_timeout=10
)

@app.middleware("http")
async def add_student_id_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Student-ID"] = STUDENT_ID
    return response


async def call_external_llm(prompt: str):
    async with httpx.AsyncClient(timeout=2.0) as client:
        response = await client.post(
            "http://localhost:9999/fake-llm",
            json={"prompt": prompt}
        )
        response.raise_for_status()
        return response.json()


@app.get("/")
async def home():
    return {
        "message": "StudySync backend is running",
        "student_id": STUDENT_ID
    }


@app.post("/ask-ai")
async def ask_ai(prompt: str):
    try:
        result = await llm_breaker.call_async(call_external_llm, prompt)
        return {
            "status": "success",
            "answer": result
        }

    except pybreaker.CircuitBreakerError:
        return JSONResponse(
            status_code=503,
            content={
                "status": "fallback",
                "message": "AI service is temporarily unavailable. Please try again later."
            }
        )

    except Exception:
        return JSONResponse(
            status_code=503,
            content={
                "status": "fallback",
                "message": "External LLM failed, but the app is still responsive."
            }
        )