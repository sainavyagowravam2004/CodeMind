
from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from backend.database import Base


class ResumeSkill(Base):
    __tablename__ = "resume_skills"

    id = Column(Integer, primary_key=True, index=True)

    resume_id = Column(
        Integer,
        ForeignKey("resumes.id"),
        nullable=False
    )

    skill_id = Column(
        Integer,
        ForeignKey("skills.id"),
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "resume_id",
            "skill_id",
            name="unique_resume_skill"
        ),
    )
