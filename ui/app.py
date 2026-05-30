import streamlit as st
import requests

st.set_page_config(
    page_title="EvalAI",
    page_icon="📋",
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

st.markdown('<div class="main-header">EvalAI</div>', unsafe_allow_html=True)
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
                response = requests.post(
                    "http://localhost:8000/screening/",
                    files={
                        "resume": resume_file,
                        "jd": jd_file
                    },
                    timeout=120
                )

                if response.status_code == 200:
                    response_data = response.json()

                    st.markdown("---")

                    status = response_data.get("candidate_status", "Unknown")
                    reason = response_data.get("reason", "No details available")
                    skill_match = response_data.get("skill_match_percentage", 0)
                    skill_match = max(1, min(99, int(skill_match)))
                    experience = response_data.get("experience", 0)
                    matched_skills = response_data.get("matched_skills", [])
                    not_matched_skills = response_data.get("not_matched_skills", [])

                    if status == "Selected":
                        st.success("SELECTED")
                    else:
                        st.error("REJECTED")

                    metric_col1, metric_col2, metric_col3 = st.columns(3)

                    with metric_col1:
                        st.metric("Skill Match", f"{skill_match}%", delta="Required: 50%")

                    with metric_col2:
                        exp_display = f"{experience} years" if experience else "N/A"
                        st.metric("Experience", exp_display)

                    with metric_col3:
                        passed = "\u2713" if skill_match >= 50 else "\u2717"
                        st.metric("Eligibility", passed)

                    st.markdown("---")

                    st.subheader("Decision Reason")
                    st.write(reason)

                    if matched_skills or not_matched_skills:
                        skill_col1, skill_col2 = st.columns(2)

                        with skill_col1:
                            st.subheader("Matched Skills")
                            with st.container(border=True):
                                if matched_skills:
                                    for i in range(0, len(matched_skills), 3):
                                        row = matched_skills[i:i+3]
                                        cols = st.columns(len(row))
                                        for col, skill in zip(cols, row):
                                            col.caption(f"`{skill}`")
                                else:
                                    st.caption("No skills matched")

                        with skill_col2:
                            st.subheader("Not Matched")
                            with st.container(border=True):
                                if not_matched_skills:
                                    for i in range(0, len(not_matched_skills), 3):
                                        row = not_matched_skills[i:i+3]
                                        cols = st.columns(len(row))
                                        for col, skill in zip(cols, row):
                                            col.caption(f"`{skill}`")
                                else:
                                    st.caption("All skills matched")

                else:
                    error_data = response.json() if response.headers.get("content-type") == "application/json" else {"error": response.text}
                    st.error(f"Backend error: {error_data.get('error', error_data.get('details', 'Unknown error'))}")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to backend. Make sure FastAPI is running on http://localhost:8000")
            except requests.exceptions.Timeout:
                st.error("Request timeout (120s). The analysis is taking too long. Please try again.")
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("---")
st.caption("EvalAI \u2022 Powered by Gemini AI")
