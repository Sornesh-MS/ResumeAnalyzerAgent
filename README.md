# 🧠 AI Resume Analyzer Agent

An AI-powered Resume Screening System built using FastAPI, Streamlit, and OpenAI.

This project automates resume evaluation by extracting structured data from resumes and job descriptions, and intelligently determining candidate suitability using Large Language Models.

---

## 🚀 Overview

The system performs:

- 📄 PDF Resume Parsing
- 🤖 AI-based Candidate Information Extraction
- 📋 AI-based Job Description Analysis
- 🧠 Intelligent Candidate Evaluation
- 📊 Structured JSON Output for Decision Making

The evaluation is based on:
- Skill matching percentage (minimum 50%)
- Experience range validation (with ±2 year tolerance)
- Context-aware skill mapping (e.g., DevOps → CI/CD)

---

## 🏗 Architecture

### Agent Pipeline

1. **Resume Extraction Agent**
   - Extracts structured candidate data from raw resume text.

2. **Job Description Extraction Agent**
   - Extracts required skills and experience range from JD.

3. **Evaluation Agent**
   - Compares both JSON outputs.
   - Calculates skill match percentage.
   - Validates experience range.
   - Returns structured decision output.

---

## 📦 Tech Stack

- **Python**
- **FastAPI** (Backend API)
- **Streamlit** (Frontend UI)
- **OpenAI API** (LLM processing)
- **PyPDF2** (PDF text extraction)
- **Uvicorn** (ASGI server)

---

