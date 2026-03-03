from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from prompt import CANDIDATE_EVALUATION

# load the environment variables;


load_dotenv()


api_key=os.getenv("OPENAI_API_KEY")
client=OpenAI(api_key=api_key)
print("API KEY:", os.getenv("OPENAI_API_KEY"))


def evaluation(resume_json:str, jd_json:str)->str:
    """This is a function to evaluate the candidate based on the resume and job description using OpenAI API"""

    prompt=CANDIDATE_EVALUATION.format(resume_json=resume_json, jd_json=jd_json)

    try:
        response = client.chat.completions.create(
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
            "candidate_status": "Rejected",
            "reason": "Evaluation failed due to internal error.",
            "matched_skills": [],
            "skill_match_percentage": 0,
            "experience": 0
        })
        
    
   


