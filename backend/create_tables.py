
from backend.database import Base, engine

from backend.models import (
    User,
    Project,
    Repository,
    Resume,
    Skill,
    ResumeSkill,
    Job,
    JobSkill,
    SkillMatch
)

Base.metadata.create_all(bind=engine)

print("All CodeMind database tables are ready!")
