import sys
from pathlib import Path

import streamlit as st

project_root = str(Path(__file__).resolve().parents[1])
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from screening import screen_documents

st.set_page_config(
    page_title="EvalAI",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
    <style>
    .main-header {
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .sub-header {
        text-align: center;
        font-size: 1em;
        color: #666;
        margin-bottom: 30px;
    }
    [data-testid="stFileUploadDropzone"] button {
        display: none !important;
    }
    [data-testid="stFileUploadDropzone"] [data-testid="stBaseButton-secondary"] {
        display: none !important;
    }
    [data-testid="stFileUploadDropzone"] small {
        display: block !important;
    }
    section[data-testid="stSidebar"] {
        display: none !important;
    }
    div[data-baseweb="upload"] button[aria-label="Browse files"] {
        display: none !important;
    }
    div[data-baseweb="upload"] span[aria-label="upload"] {
        display: none !important;
    }
    button[title="Clear file"] {
        display: block !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<div class="main-header">🔍EvalAI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Resume & Job Match Analyzer</div>', unsafe_allow_html=True)
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Resume")
    resume_file = st.file_uploader("Upload Resume PDF", type=["pdf"], key="resume", accept_multiple_files=False)
    if resume_file:
        st.caption(f"✓ {resume_file.name}")

with col2:
    st.subheader("Job Description")
    jd_file = st.file_uploader("Upload Job Description PDF", type=["pdf"], key="jd", accept_multiple_files=False)
    if jd_file:
        st.caption(f"✓ {jd_file.name}")

st.markdown("---")

col_center = st.columns([1, 2, 1])
with col_center[1]:
    submit_btn = st.button("Analyze Match", use_container_width=True, type="primary")

if submit_btn:
    if not resume_file:
        st.error("Please upload a resume")
    elif not jd_file:
        st.error("Please upload a job description")
    else:
        with st.spinner("Analyzing... This may take up to a minute."):
            try:
                response_data = screen_documents(resume_file, jd_file)
                st.markdown("---")

                status = response_data.get("candidate_status", "Unknown")
                reason = response_data.get("reason", "No details available")
                skill_match = int(response_data.get("skill_match_percentage", 0))
                skill_match = max(0, min(100, skill_match))
                experience = response_data.get("experience")
                matched_skills = response_data.get("matched_skills", [])
                not_matched_skills = response_data.get("not_matched_skills", [])

                if status == "Selected":
                    st.success("SELECTED")
                elif status == "Rejected":
                    st.error("REJECTED")
                else:
                    st.warning("The analysis returned an unknown candidate status.")

                metric_col1, metric_col2, metric_col3 = st.columns(3)
                metric_col1.metric("Skill Match", f"{skill_match}%", delta="Required: 50%")
                metric_col2.metric(
                    "Experience",
                    f"{experience} years" if experience is not None else "N/A",
                )
                metric_col3.metric(
                    "Eligibility", "✓" if status == "Selected" else "✗"
                )

                st.markdown("---")
                st.subheader("Decision Reason")
                st.write(reason)

                skill_col1, skill_col2 = st.columns(2)
                with skill_col1:
                    st.subheader("Matched Skills")
                    with st.container(border=True):
                        if matched_skills:
                            st.write(", ".join(matched_skills))
                        else:
                            st.caption("No skills matched")

                with skill_col2:
                    st.subheader("Not Matched")
                    with st.container(border=True):
                        if not_matched_skills:
                            st.write(", ".join(not_matched_skills))
                        else:
                            st.caption("All skills matched")
            except Exception as exc:
                st.error(str(exc))

st.markdown("---")
st.caption("EvalAI \u2022 Powered by Gemini AI")
