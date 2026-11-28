
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.interview_service import (
    generate_interview_questions,
    evaluate_answer
)

router = APIRouter(
    prefix="/interview",
    tags=["AI Interview"]
)


class QuestionRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=100)
    difficulty: str = Field(default="Beginner")
    count: int = Field(default=5, ge=1, le=10)


class AnswerRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    answer: str = Field(min_length=1, max_length=5000)


@router.post("/generate-questions")
def generate_questions(data: QuestionRequest):
    try:
        questions = generate_interview_questions(
            data.topic,
            data.difficulty,
            data.count
        )

        return {
            "success": True,
            "topic": data.topic,
            "difficulty": data.difficulty,
            "questions": questions
        }

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    except Exception:
        import logging
        logging.exception("Interview question generation failed")
        raise HTTPException(
            status_code=502,
            detail="Question generation failed. Check backend terminal."
        )


@router.post("/evaluate-answer")
def evaluate_candidate_answer(data: AnswerRequest):
    try:
        feedback = evaluate_answer(
            data.question,
            data.answer
        )

        return {
            "success": True,
            "feedback": feedback
        }

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    except Exception:
        import logging
        logging.exception("Interview answer evaluation failed")
        raise HTTPException(
            status_code=502,
            detail="Answer evaluation failed. Check backend terminal."
        )
