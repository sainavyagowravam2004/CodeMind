
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
import logging

from backend.services.repository_analyzer import analyze_github_repository
from backend.services.github_service import fetch_github_file
from backend.services.ai_review_service import review_code

router = APIRouter(
    prefix="/github",
    tags=["GitHub Analysis"]
)


class RepositoryAnalysisRequest(BaseModel):
    owner: str = Field(min_length=1, max_length=100)
    repo: str = Field(min_length=1, max_length=100)


@router.post("/analyze-repository")
def analyze_repository(data: RepositoryAnalysisRequest):
    try:
        return analyze_github_repository(data.owner, data.repo)
    except Exception:
        logging.exception("Repository analysis failed")
        raise HTTPException(
            status_code=400,
            detail="Repository analysis failed. Check the repository and try again."
        )


@router.post("/ai-review-repository")
def ai_review_repository(data: RepositoryAnalysisRequest):
    try:
        static_results = analyze_github_repository(
            data.owner, data.repo
        )

        ai_reviews = []

        # Limit AI reviews to the first 3 Python files
        # to control API usage and response time.
        for file_info in static_results.get("files", [])[:3]:
            try:
                code = fetch_github_file(
                    data.owner,
                    data.repo,
                    file_info["path"]
                )

                ai_result = review_code(code)

                ai_reviews.append({
                    "file": file_info["path"],
                    "ai_review": ai_result
                })

            except Exception:
                logging.exception(
                    "AI review failed for file: %s",
                    file_info.get("path")
                )

                ai_reviews.append({
                    "file": file_info.get("path"),
                    "error": "AI review failed for this file."
                })

        return {
            "success": True,
            "repository": f"{data.owner}/{data.repo}",
            "files_analyzed": static_results.get("files_analyzed", 0),
            "static_analysis": static_results,
            "ai_reviewed_files": len(ai_reviews),
            "ai_reviews": ai_reviews
        }

    except Exception:
        logging.exception("Repository AI review failed")
        raise HTTPException(
            status_code=502,
            detail="Repository AI review failed. Check the backend terminal."
        )
