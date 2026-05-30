"""
FastAPI application for resume screening using Gemini API.
"""

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from parsepdf import parse_pdf
from agents.resume_agent import analyze_resume
from agents.jd_agent import jd_extract
from agents.evalution import evaluation
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/screening/")
async def upload_resume(resume: UploadFile = File(...), jd: UploadFile = File(...)):
    """
    Endpoint to upload both resume and job description files.
    """
    print("Received resume file:", resume.filename)
    print("Received JD file:", jd.filename)

    try:
        resume_text = parse_pdf(resume.file)
        if not resume_text or resume_text.startswith("Error"):
            return JSONResponse(
                status_code=400,
                content={"error": "Failed to parse resume PDF", "details": resume_text}
            )

        candidate_details = analyze_resume(resume_text)

        jd_text = parse_pdf(jd.file)
        if not jd_text or jd_text.startswith("Error"):
            return JSONResponse(
                status_code=400,
                content={"error": "Failed to parse JD PDF", "details": jd_text}
            )

        jd_details = jd_extract(jd_text)

        final_evaluation = evaluation(candidate_details, jd_details)
        print("Evaluation result:", final_evaluation)

        result_json = json.loads(final_evaluation)
        return JSONResponse(content=result_json)

    except json.JSONDecodeError as e:
        return JSONResponse(
            status_code=500,
            content={"error": "Invalid JSON from evaluation agent", "details": str(e)}
        )
    except Exception as e:
        print(f"Error in screening endpoint: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": "Internal server error", "details": str(e)}
        )
