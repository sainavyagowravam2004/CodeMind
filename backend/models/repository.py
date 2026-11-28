
from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database import Base


class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    github_url = Column(String(500), nullable=False)

    project_id = Column(
        Integer,
        ForeignKey("projects.id"),
        nullable=False
    )
