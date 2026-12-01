import json

from agents.evalution import evaluation
from agents.jd_agent import jd_extract
from agents.resume_agent import analyze_resume
from parsepdf import parse_pdf


def screen_documents(resume_file, jd_file) -> dict:
    resume_text = parse_pdf(resume_file)
    candidate_details = analyze_resume(resume_text)

    jd_text = parse_pdf(jd_file)
    jd_details = jd_extract(jd_text)

    try:
        result = json.loads(evaluation(candidate_details, jd_details))
    except (json.JSONDecodeError, TypeError) as exc:
        raise RuntimeError("The evaluation agent returned invalid JSON.") from exc

    if not isinstance(result, dict):
        raise RuntimeError("The evaluation agent response must be a JSON object.")
    return result
