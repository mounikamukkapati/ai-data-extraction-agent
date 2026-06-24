def mock_llm_extract(text):
    return {
        "name": "Mounika Mukkapati",
        "email": "mukkapati27@gmail.com",
        "phone": "732-954-9599",
        "skills": ["Python", "SQL", "FastAPI"],
        "experience": [],
        "education": ["Rutgers University"]
    }


def extract_resume_structured(text, use_mock=True):
    """
    Switch between mock LLM and real GPT later.
    """
    if use_mock:
        return mock_llm_extract(text)

    # GPT version will go here later
    raise NotImplementedError("GPT mode not enabled yet")