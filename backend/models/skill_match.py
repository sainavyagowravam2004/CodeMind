
from sqlalchemy import (
    Column,
    Integer,
    Float,
    Text,
    ForeignKey,
    UniqueConstraint
)

from backend.database import Base


class SkillMatch(Base):
    __tablename__ = "skill_matches"

    id = Column(Integer, primary_key=True, index=True)

    resume_id = Column(
        Integer,
        ForeignKey("resumes.id"),
        nullable=False
    )

    job_id = Column(
        Integer,
        ForeignKey("jobs.id"),
        nullable=False
    )

    match_percentage = Column(
        Float,
        nullable=False
    )

    matched_skills = Column(
        Text,
        nullable=True
    )

    missing_skills = Column(
        Text,
        nullable=True
    )

    __table_args__ = (
        UniqueConstraint(
            "resume_id",
            "job_id",
            name="unique_resume_job_match"
        ),
    )
