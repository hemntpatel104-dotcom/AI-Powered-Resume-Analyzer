
import streamlit as st
from utils.pdf_extractor import extract_text_from_pdf
from utils.ai_analyzer import analyze_resume
st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)
st.title("AI Resume Analyzer")
st.write(
    "Upload your resume and get AI-powered resume analysis "
    "and career suggestions."
)
uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)
if uploaded_file is not None:
    st.success(f"Uploaded: {uploaded_file.name}")
    if st.button("Analyze Resume", type="primary"):
        try:
            with st.spinner("Extracting resume text...."):
                resume_text = extract_text_from_pdf(uploaded_file)
            with st.spinner("Analyzing your resume with AI..."):
                analysis = analyze_resume(resume_text)
            st.subheader("Resume Analysis")
            st.markdown(analysis)
        except ValueError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")
