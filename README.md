# Resume Analyzer Agent

Resume Analyzer compares a resume PDF with a job-description PDF. It extracts candidate and role details with Gemini, then reports matched skills, experience, and a screening recommendation.

## Features

- Upload a resume and job description as text-based PDFs.
- Extract candidate details and job requirements with Gemini.
- Show matched skills, unmatched skills, experience, and the model's recommendation.
- Run the Streamlit interface or use the FastAPI endpoint.

Scanned/image-only PDFs are not OCR-processed. The analysis is an aid for review, not an automated hiring decision.

## Run locally

Use Python 3.10 or newer:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:GEMINI_API_KEY = "your_gemini_api_key"
streamlit run ui/app.py
```

The UI is available at `http://localhost:8501`. To run the optional API instead:

```powershell
uvicorn main:app --host 0.0.0.0 --port 8000
```

`POST /screening/` accepts multipart form fields named `resume` and `jd`, both PDF files.

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. In [Streamlit Community Cloud](https://share.streamlit.io), create an app and select the repository and branch.
3. Set the app's main file path to `ui/app.py`.
4. In **Advanced settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "your_gemini_api_key"
   ```

5. Deploy and open the app URL.

Keep local `.env` files and personal PDF documents out of the repository. Anyone who can access the deployed app may be able to submit requests using your Gemini project's quota or billing.

## Project layout

- `ui/app.py` — Streamlit interface
- `screening.py` — shared resume/JD analysis pipeline
- `main.py` — FastAPI endpoint
- `agents/` — Gemini extraction and evaluation
- `parsepdf.py` — PDF text extraction

## Privacy

The app sends extracted resume and job-description text to the configured Gemini API. Do not upload documents unless you have permission to process them.
