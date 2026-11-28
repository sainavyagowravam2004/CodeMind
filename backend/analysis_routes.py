
import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.code_analyzer import analyze_python_code
from backend.services.ai_review_service import review_code

router = APIRouter(prefix="/analysis", tags=["Code Analysis"])


class CodeRequest(BaseModel):
    code: str = Field(min_length=1, max_length=100000)


# Static analysis only — does not call Gemini.
@router.post("/python")
def analyze_code(data: CodeRequest):
    return analyze_python_code(data.code)


# Combined endpoint — returns static results immediately.
# AI review is now a separate operation.
@router.post("/python/full-review")
def full_code_review(data: CodeRequest):
    static_results = analyze_python_code(data.code)

    return {
        "success": True,
        "static_analysis": static_results,
        "ai_review": None,
        "ai_review_available": False,
        "message": "Static analysis completed. Use /analysis/python/ai-review for the separate AI review."
    }


# AI review only — Gemini is called when this endpoint is requested.
@router.post("/python/ai-review")
def ai_code_review(data: CodeRequest):
    try:
        ai_results = review_code(data.code)

        return {
            "success": True,
            "ai_review": ai_results
        }

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    except Exception:
        logging.exception("Gemini AI review failed")

        raise HTTPException(
            status_code=502,
            detail="Gemini AI review is temporarily unavailable. Please try again later."
        )
