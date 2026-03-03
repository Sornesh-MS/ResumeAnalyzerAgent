"""
Create a FastAPI application that integrates with OpenAI's API to process resumes.
This application will read resumes from a specified directory, extract text from PDF files,
and use OpenAI's API to analyze the content of the resumes.

The application will also handle file uploads and provide endpoints for resume processing.

- Create an API endpoint to upload resumes.
- Create a function that reads the pdf files using the PyPDF2 library and extracts text.
- Use OpenAI's API to analyze the extracted text.
"""

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from parsepdf import parse_pdf
from agents.resume_agent import analyze_resume
from agents.jd_agent import jd_extract
from agents.evalution import evaluation
import json

app = FastAPI()

@app.post("/screening/")
async def upload_resume(resume: UploadFile = File(...)):
    """
    Endpoint to upload a resume file.
    """
    print("Received resume file:", resume.filename)

    resume_text = parse_pdf(resume.file)

    candidate_details = analyze_resume(resume_text)

    jd_text = ""
    with open ("jd/SDE JD.pdf","rb") as file:
        jd_text = parse_pdf(file)

    jd_details = jd_extract(jd_text)

    final_evaluation = evaluation(candidate_details, jd_details)

    print("Evaluation result:", final_evaluation)

    try:
        result_json = json.loads(final_evaluation)
    except Exception as e:
        return {"error": "Invalid JSON from evaluation agent", "details": str(e)}
    return JSONResponse(content=result_json)
    
    