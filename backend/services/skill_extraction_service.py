
import re

SKILL_CATALOG = {
    "Programming Languages": [
        "Python", "Java", "JavaScript", "C++", "C",
    ],
    "Backend Development": [
        "Flask", "FastAPI", "Django", "Node.js",
    ],
    "Frontend Development": [
        "HTML", "CSS", "React", "Bootstrap",
    ],
    "Databases": [
        "SQL", "MySQL", "PostgreSQL", "MongoDB",
    ],
    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning",
        "Generative AI", "NLP",
    ],
    "Cloud and Security": [
        "AWS", "Azure", "Cloud Security",
        "Cyber Security", "Linux",
    ],
    "Tools": [
        "Git", "GitHub", "VS Code", "Docker",
    ],
}


def extract_skills(resume_text):
    if not resume_text:
        return []

    found_skills = []
    normalized_text = resume_text.lower()

    for category, skills in SKILL_CATALOG.items():
        for skill in skills:
            pattern = (
                r"(?<![a-zA-Z0-9])"
                + re.escape(skill.lower())
                + r"(?![a-zA-Z0-9])"
            )

            if re.search(pattern, normalized_text):
                found_skills.append({
                    "name": skill,
                    "category": category
                })

    return found_skills
