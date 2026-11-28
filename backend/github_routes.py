from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.github_service import fetch_github_file
from backend.services.code_analyzer import analyze_python_code
from backend.services.ai_review_service import review_code
from backend.services.repository_analyzer import analyze_github_repository

router = APIRouter(prefix="/github", tags=["GitHub Analysis"])


class GitHubFileRequest(BaseModel):
    owner: str = Field(min_length=1, max_length=100)
    repo: str = Field(min_length=1, max_length=100)
    path: str = Field(min_length=1, max_length=500)

class RepositoryAnalysisRequest(BaseModel):
    owner: str = Field(min_length=1, max_length=100)
    repo: str = Field(min_length=1, max_length=100)


def get_python_file(data: GitHubFileRequest) -> str:
    if not data.path.lower().endswith(".py"):
        raise HTTPException(
            status_code=422,
            detail="Please provide a Python file path."
        )

    try:
        code = fetch_github_file(data.owner, data.repo, data.path)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not fetch the file. Check the repository and path."
        )

    if len(code) > 100_000:
        raise HTTPException(
            status_code=413,
            detail="File is too large to analyze."
        )

    return code


@router.post("/analyze-file")
def analyze_github_file(data: GitHubFileRequest):
    code = get_python_file(data)

    return {
        "repository": f"{data.owner}/{data.repo}",
        "file": data.path,
        "analysis": analyze_python_code(code)
    }


@router.post("/ai-review-file")
def ai_review_github_file(data: GitHubFileRequest):
    code = get_python_file(data)

    static_results = analyze_python_code(code)

    try:
        ai_results = review_code(code)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception:
        import logging
        logging.exception("GitHub AI review failed")
        raise HTTPException(
            status_code=502,
            detail="AI review failed. Check the backend terminal."
        )

    return {
        "success": True,
        "repository": f"{data.owner}/{data.repo}",
        "file": data.path,
        "static_analysis": static_results,
        "ai_review": ai_results
    }



@router.post("/ai-review-repository")
def ai_review_github_repository(data: RepositoryAnalysisRequest):
    try:
        # Perform static analysis on the repository
        static_results = analyze_github_repository(
            data.owner,
            data.repo
        )

        files = static_results.get("files", [])

        if not files:
            raise HTTPException(
                status_code=404,
                detail="No Python files found to review."
            )

        # Limit the AI request to avoid oversized requests
        combined_code = ""
        max_files = 3
        max_characters = 12000

        for file in files[:max_files]:
            remaining = max_characters - len(combined_code)

            if remaining <= 0:
                break

            code = fetch_github_file(
                data.owner,
                data.repo,
                file["path"]
            )

            code = code[:remaining]

            combined_code += (
                f"\n\n# File: {file['path']}\n"
                f"{code}"
            )

        if not combined_code.strip():
            raise HTTPException(
                status_code=404,
                detail="No Python code available for AI review."
            )

        # Generate AI review
        ai_results = review_code(combined_code)

        return {
            "success": True,
            "repository": f"{data.owner}/{data.repo}",
            "files_reviewed_by_ai": max_files if len(files) >= max_files else len(files),
            "static_analysis": static_results,
            "ai_review": ai_results
        }

    except HTTPException:
        raise

    except Exception:
        import logging
        logging.exception("GitHub AI repository review failed")

        raise HTTPException(
            status_code=502,
            detail="AI repository review failed. Check the backend terminal."
        )
