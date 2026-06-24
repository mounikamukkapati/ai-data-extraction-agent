from extract_text import extract_text_from_pdf
from llm_extract import extract_resume_structured
import json

def main():
    pdf_path = "data/sample_resume.pdf"

    # Step 1: extract text
    text = extract_text_from_pdf(pdf_path)

    print("\n--- RAW TEXT ---\n")
    print(text[:800])

    # Step 2: mock LLM extraction
    result = extract_resume_structured(text, use_mock=True)

    print("\n--- STRUCTURED OUTPUT ---\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()