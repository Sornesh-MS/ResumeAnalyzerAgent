from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from prompt import EXTRACT_CANDIDATE_DETAILS

# load the environment variables;


load_dotenv()

#geting started with clinet with api keys

api_key=os.getenv("OPENAI_API_KEY")
client=OpenAI(api_key=api_key)

def analyze_resume(text:str)->str:
    """This is a function to analyze the extracted text from the resume using OpenAI API"""

    prompt=EXTRACT_CANDIDATE_DETAILS.format(resume_text=text)

    try:
        response=client.chat.completions.create(
            model="gpt-4o-min",
            messages=[
                {"role":"user",
                "content":prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error: {e}")

        return json.dumps({
            "name": None,
            "email": None,
            "phone": None,
            "education": None,
            "work_experience": None,
            "skills": [],
            "certifications": []
        })
    
   


