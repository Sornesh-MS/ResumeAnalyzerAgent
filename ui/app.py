import streamlit as st
import requests

st.title("Resume Analyzer")

uploaded_file = st.file_uploader("upload your resume", type=["pdf"])

if uploaded_file:
    st.write("Resume uploaded successfully")

if st.button("submit"):
    response = requests.post(
        "http://localhost:8000/screening/",
        files={"resume": uploaded_file},
    )
    if response.status_code == 200:
        st.write("Resume processed successfully!")

        response_data = response.json()
        st.write("full_response ",response_data)

        st.write("Candidate Status: ", response_data.get("candidate_status"))
        st.write("Feedback: ", response_data.get("reason"))
        st.write("Skills Matched: ", response_data.get("skill_match_percentage"), "%")
    else:
        st.write("Error processing resume:", response.text)
        print("Error processing resume:", response.text)