
from sqlalchemy import Column, Integer, String, Text, ForeignKey
from backend.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(
        String(150),
        nullable=False
    )

    company = Column(
        String(150),
        nullable=True
    )

    description = Column(
        Text,
        nullable=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
