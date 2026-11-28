
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import User, Project
from backend.schemas import ProjectCreate, ProjectResponse

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("/", response_model=ProjectResponse, status_code=201)
def create_project(data: ProjectCreate, db: Session = Depends(get_db)):
    # Temporary for local testing; replace with authenticated user later.
    user = db.query(User).filter(User.id == 1).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    project = Project(name=data.name, user_id=user.id)
    db.add(project)
    db.commit()
    db.refresh(project)

    return project
