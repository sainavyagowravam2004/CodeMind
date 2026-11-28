
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import HttpUrl

from backend.database import get_db
from backend.models import Project, Repository
from backend.schemas import RepositoryCreate, RepositoryResponse

router = APIRouter(
    prefix="/repositories",
    tags=["Repositories"]
)


@router.post("/", response_model=RepositoryResponse, status_code=201)
def add_repository(
    data: RepositoryCreate,
    db: Session = Depends(get_db)
):
    try:
        url = HttpUrl(data.github_url)
    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Invalid repository URL"
        )

    if url.host != "github.com":
        raise HTTPException(
            status_code=422,
            detail="Only GitHub repository URLs are accepted"
        )

    project = db.query(Project).filter(
        Project.id == 1
    ).first()

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    repository = Repository(
        name=data.name,
        github_url=str(url),
        project_id=project.id
    )

    db.add(repository)
    db.commit()
    db.refresh(repository)

    return repository
