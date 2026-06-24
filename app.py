import streamlit as st
from src.extract_text import extract_text_from_pdf
from src.llm_extract import extract_resume_structured

st.set_page_config(
    page_title="AI Resume Extractor",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI Resume Extraction System")
st.write("Upload a resume and convert it into structured JSON instantly.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    # Save temp file
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.success("Resume uploaded successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Extracted Text")
        text = extract_text_from_pdf("temp.pdf")
        st.text_area("", text, height=400)

    with col2:
        st.subheader("🧠 Structured Output")

        if st.button("Generate JSON"):
            with st.spinner("AI is analyzing resume..."):
                result = extract_resume_structured(text)
                st.json(result)

st.markdown("---")
st.caption("Built by Mounika • AI Data Extraction Agent")