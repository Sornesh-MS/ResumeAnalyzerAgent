from openai import OpenAI
from dotenv import load_dotenv
import json
import os
from prompt import EXTRACT_JD_DETAILS

# load the environment variables;


load_dotenv()


api_key=os.getenv("OPENAI_API_KEY")
client=OpenAI(api_key=api_key)


def jd_extract(text:str)->str:
    """This is a function to analyze the extracted text from the Job Description using OpenAI API"""

    prompt=EXTRACT_JD_DETAILS.format(jd_text=text)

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
            "min_work_experience": None,
            "max_work_experience": None,
            "skills": []
        })
        
    
   


