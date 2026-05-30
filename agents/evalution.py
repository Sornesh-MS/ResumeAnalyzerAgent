from google import genai
from dotenv import load_dotenv
import os
import json
import re
from prompt import CANDIDATE_EVALUATION

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set")

client = genai.Client(api_key=api_key)

def extract_json(text: str) -> str:
    """Extract JSON from text, handling markdown code blocks and nested objects"""
    json_match = re.search(r'```(?:json)?\s*(\{.*\})\s*```', text, re.DOTALL)
    if json_match:
        return json_match.group(1)

    brace_start = text.find('{')
    if brace_start == -1:
        return text

    depth = 0
    in_string = False
    escape = False
    for i in range(brace_start, len(text)):
        c = text[i]
        if escape:
            escape = False
            continue
        if c == '\\' and in_string:
            escape = True
            continue
        if c == '"' and not escape:
            in_string = not in_string
            continue
        if in_string:
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return text[brace_start:i+1]

    return text


def evaluation(resume_json: str, jd_json: str) -> str:
    prompt = CANDIDATE_EVALUATION.format(resume_json=resume_json, jd_json=jd_json)

    try:
        response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
        json_text = extract_json(response.text)
        json.loads(json_text)
        return json_text
    except Exception as e:
        print(f"Error in evaluation: {e}")
        return json.dumps({
            "candidate_status": "Rejected",
            "reason": f"Evaluation failed: {str(e)}",
            "matched_skills": [],
            "skill_match_percentage": 0,
            "experience": 0
        })
