
from fastapi import FastAPI
from sqlalchemy import text
from backend.database import engine
from backend.routes import router
from backend.project_routes import router as project_router
from backend.repository_routes import router as repository_router
from backend.analysis_routes import router as analysis_router
from backend.github_routes import router as github_router
from backend.interview_routes import router as interview_router
from backend.resume_routes import router as resume_router
from backend.repository_analysis_routes import (
    router as repository_analysis_router
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CodeMind API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)
app.include_router(project_router)
app.include_router(repository_router)
app.include_router(analysis_router)
app.include_router(github_router)
app.include_router(repository_analysis_router)
app.include_router(interview_router)
app.include_router(resume_router)

@app.get("/")
def home():
    return {"message": "Welcome to CodeMind"}


@app.get("/health")
def health():
    return {"status": "CodeMind API is running"}


@app.get("/health/database")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {"database": "connected"}

    except Exception as error:
        print("Database connection error:", repr(error))
        return {"database": "disconnected", "error": str(error)}



from pydantic import BaseModel
from backend.services.ai_review_service import review_code


class AIReviewRequest(BaseModel):
    code: str


@app.post("/analysis/ai-review")
def ai_code_review(request: AIReviewRequest):
    try:
        review = review_code(request.code)
        return {
            "success": True,
            "ai_review": review
        }
    except ValueError as exc:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception:
        import logging
        logging.exception("Gemini AI review failed")
        from fastapi import HTTPException
        raise HTTPException(
            status_code=502,
            detail="AI review failed. Check the backend terminal for details."
        )
   



