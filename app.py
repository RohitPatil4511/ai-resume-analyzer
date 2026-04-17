import streamlit as st
from utils import *

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("🚀 AI Resume Analyzer & Optimizer")

# ------------------ INPUT ------------------

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

# Store results in session
if "analysis" not in st.session_state:
    st.session_state.analysis = None
if "skills" not in st.session_state:
    st.session_state.skills = None
if "sim_score" not in st.session_state:
    st.session_state.sim_score = None
if "improved_resume" not in st.session_state:
    st.session_state.improved_resume = None

# ------------------ ANALYZE BUTTON ------------------

if resume_file and job_desc:

    colA, colB = st.columns(2)

    with colA:
        if st.button("🔍 Analyze Resume"):

            with st.spinner("📄 Reading resume..."):
                resume_text = extract_text_from_pdf(resume_file)

            with st.spinner("🧠 Calculating similarity..."):
                st.session_state.sim_score = get_similarity_score(resume_text, job_desc)

            with st.spinner("🤖 AI analyzing..."):
                st.session_state.analysis = analyze_resume(resume_text, job_desc)

            with st.spinner("📊 Extracting skills..."):
                st.session_state.skills = extract_skills(resume_text)

            st.success("✅ Analysis Complete")

    # ------------------ IMPROVE BUTTON ------------------

    with colB:
        if st.button("🚀 Improve Resume"):

            with st.spinner("✨ Improving resume with AI..."):
                resume_text = extract_text_from_pdf(resume_file)
                st.session_state.improved_resume = improve_resume(resume_text, job_desc)

            st.success("✅ Resume Improved")

# ------------------ DISPLAY RESULTS ------------------

if st.session_state.analysis:

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Semantic Score", f"{st.session_state.sim_score}%")
        st.metric("AI Match Score", st.session_state.analysis.get("match_score"))

    with col2:
        st.subheader("🛠 Skills")
        if st.session_state.skills and st.session_state.skills.get("skills"):
            st.write(st.session_state.skills["skills"])
        else:
            st.warning("No skills extracted")

    st.subheader("❌ Missing Skills")
    st.write(st.session_state.analysis.get("missing_skills"))

    st.subheader("💪 Strengths")
    st.write(st.session_state.analysis.get("strengths"))

    st.subheader("📈 Suggestions")
    st.write(st.session_state.analysis.get("suggestions"))

# ------------------ SHOW IMPROVED RESUME ------------------

if st.session_state.improved_resume:

    st.subheader("📄 Improved Resume")

    st.text_area(
        "Optimized Resume",
        st.session_state.improved_resume,
        height=400
    )

    st.download_button(
        label="📥 Download Improved Resume",
        data=st.session_state.improved_resume,
        file_name="improved_resume.txt",
        mime="text/plain"
    )