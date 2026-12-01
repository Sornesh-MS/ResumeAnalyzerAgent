from google import genai
from dotenv import load_dotenv
import json
import os
import re
from prompt import EXTRACT_JD_DETAILS

load_dotenv()


def get_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Set GEMINI_API_KEY in the environment to analyze job descriptions.")
    return genai.Client(api_key=api_key)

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


def jd_extract(text: str) -> str:
    prompt = EXTRACT_JD_DETAILS.format(jd_text=text)

    try:
        client = get_client()
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite", contents=prompt
        )
        json_text = extract_json(response.text or "")
        json.loads(json_text)
        return json_text
    except Exception as exc:
        raise RuntimeError(f"Job description extraction failed: {exc}") from exc
