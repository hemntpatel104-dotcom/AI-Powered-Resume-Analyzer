import streamlit as st
from utils.pdf_extractor import extract_text_from_pdf
from utils.ai_analyzer import analyze_resume

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "last_uploaded_file" not in st.session_state:
    st.session_state.last_uploaded_file = None
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume (PDF) to get an ATS check, skill audit, and personalized career roadmap.")
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    if st.session_state.last_uploaded_file != uploaded_file.name:
        st.session_state.analysis_result = None
        st.session_state.last_uploaded_file = uploaded_file.name
    st.success(f"Uploaded: **{uploaded_file.name}**")
    if st.button("Analyze Resume", type="primary"):
        try:
            with st.spinner("Extracting text from PDF..."):
                resume_text = extract_text_from_pdf(uploaded_file)
            if not resume_text or len(resume_text.strip()) < 50:
                st.warning(
                    "⚠️ Could not extract enough text. Make sure your PDF is text-based and not a scanned image."
                )
            else:
                with st.spinner("Analyzing your resume with Gemini AI... (takes ~10-15 sec)"):
                    st.session_state.analysis_result = analyze_resume(resume_text)
        except ValueError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")

if st.session_state.analysis_result:
    st.divider()
    
    header_col, btn_col = st.columns([4, 1])
    with header_col:
        st.subheader("📊 Resume Analysis Report")
    with btn_col:
        st.download_button(
            label="📥 Download Report",
            data=st.session_state.analysis_result,
            file_name=f"Resume_Analysis_{uploaded_file.name.rsplit('.', 1)[0]}.md",
            mime="text/markdown"
        )

    st.markdown(st.session_state.analysis_result)
