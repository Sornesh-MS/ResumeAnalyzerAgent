"""
FastAPI application for resume screening using Gemini API.
"""

import logging

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from screening import screen_documents

logger = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/screening/")
async def upload_resume(resume: UploadFile = File(...), jd: UploadFile = File(...)):
    try:
        return JSONResponse(content=screen_documents(resume.file, jd.file))
    except ValueError as exc:
        return JSONResponse(
            status_code=400,
            content={"error": str(exc)},
        )
    except Exception:
        logger.exception("Resume screening failed")
        return JSONResponse(
            status_code=500,
            content={"error": "Resume screening failed. Check the server logs and API configuration."},
        )
