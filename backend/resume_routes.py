
import logging
from pathlib import Path

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import Resume, Skill, ResumeSkill
from backend.services.resume_service import save_resume_file
from backend.services.skill_extraction_service import extract_skills


router = APIRouter(
    prefix="/resumes",
    tags=["Resume Analysis"]
)


@router.post("/upload", status_code=201)
def upload_resume(
    user_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = None

    try:
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        saved_path, extracted_text = save_resume_file(file)
        file_path = Path(saved_path)

        resume = Resume(
            filename=file.filename,
            file_path=saved_path,
            extracted_text=extracted_text,
            user_id=user_id
        )

        db.add(resume)
        db.commit()
        db.refresh(resume)

        return {
            "success": True,
            "message": "Resume uploaded successfully.",
            "resume_id": resume.id,
            "filename": resume.filename,
            "extracted_text": extracted_text
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        db.rollback()

        if file_path and file_path.exists():
            file_path.unlink()

        logging.exception("Resume upload failed")

        raise HTTPException(
            status_code=500,
            detail="Resume upload failed. Check backend terminal."
        )

    finally:
        file.file.close()


@router.post("/{resume_id}/extract-skills")
def extract_resume_skills(
    resume_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    try:
        resume = db.query(Resume).filter(
            Resume.id == resume_id,
            Resume.user_id == user_id
        ).first()

        if not resume:
            raise HTTPException(
                status_code=404,
                detail="Resume not found for this user."
            )

        if not resume.extracted_text:
            raise HTTPException(
                status_code=400,
                detail="Resume contains no extracted text."
            )

        detected_skills = extract_skills(resume.extracted_text)

        saved_skills = []

        for item in detected_skills:
            skill = db.query(Skill).filter(
                Skill.name == item["name"]
            ).first()

            if not skill:
                skill = Skill(
                    name=item["name"],
                    category=item["category"]
                )
                db.add(skill)
                db.flush()

            existing_link = db.query(ResumeSkill).filter_by(
                resume_id=resume_id,
                skill_id=skill.id
            ).first()

            if not existing_link:
                db.add(
                    ResumeSkill(
                        resume_id=resume_id,
                        skill_id=skill.id
                    )
                )

            saved_skills.append({
                "id": skill.id,
                "name": skill.name,
                "category": skill.category
            })

        db.commit()

        return {
            "success": True,
            "resume_id": resume_id,
            "total_skills_found": len(saved_skills),
            "skills": saved_skills
        }

    except HTTPException:
        raise

    except Exception:
        db.rollback()
        logging.exception("Resume skill extraction failed")

        raise HTTPException(
            status_code=500,
            detail="Skill extraction failed. Check backend terminal."
        )
