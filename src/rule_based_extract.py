import re

def extract_structured_resume(text):
    data = {
        "name": None,
        "email": None,
        "phone": None,
        "skills": [],
        "experience": [],
        "education": []
    }

    # -------- NAME (first line heuristic)
    lines = text.split("\n")
    if lines:
        data["name"] = lines[0].strip()

    # -------- EMAIL
    email_match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    if email_match:
        data["email"] = email_match.group(0)

    # -------- PHONE
    phone_match = re.search(r'\d{3}[-\s]?\d{3}[-\s]?\d{4}', text)
    if phone_match:
        data["phone"] = phone_match.group(0)

    # -------- SKILLS (simple keyword-based extraction)
    skill_keywords = [
        "Python", "Java", "SQL", "JavaScript", "React",
        "FastAPI", "SQLite", "HTML", "CSS", "C++"
    ]

    for skill in skill_keywords:
        if skill.lower() in text.lower():
            data["skills"].append(skill)

    # -------- EXPERIENCE (simple section capture)
    if "WORK EXPERIENCE" in text:
        exp_section = text.split("WORK EXPERIENCE")[-1]
        exp_lines = exp_section.split("\n")[:10]
        data["experience"] = [l.strip() for l in exp_lines if l.strip()]

    # -------- EDUCATION (basic heuristic)
    if "education" in text.lower():
        data["education"].append("Mentioned in resume")

    return data