import google.generativeai as genai
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

def extract_json(text: str) -> str:
    """Extract JSON from text, handling markdown code blocks"""
    # Try to extract JSON from markdown code blocks
    json_match = re.search(r'```(?:json)?\s*({.*?})\s*```', text, re.DOTALL)
    if json_match:
        print("Found JSON in markdown block")
        return json_match.group(1)
    
    # Try to find JSON directly - use more lenient matching
    json_match = re.search(r'({[\s\S]*?})', text, re.DOTALL)
    if json_match:
        print("Found JSON directly")
        return json_match.group(1)
    
    return text

# Test with a simple prompt
test_prompt = """
Extract JSON from this: 
{"name": "Test", "age": 25}
"""

model = genai.GenerativeModel('gemini-1.5-flash')
response = model.generate_content(test_prompt)
print("Raw response:")
print(response.text)
print("\nExtracted JSON:")
extracted = extract_json(response.text)
print(extracted)
print("\nValidating JSON:")
try:
    json.loads(extracted)
    print("JSON is valid!")
except Exception as e:
    print(f"JSON validation failed: {e}")
