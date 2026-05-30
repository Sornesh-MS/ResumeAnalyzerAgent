EXTRACT_CANDIDATE_DETAILS = """
You are an expert in resume screening. Your task is to extract relevant details from a resume.
You will receive a resume in text format, and you need to identify key information such as:
- name (string)
- email (string)
- phone (string)
- education (string or null)
- work_experience (integer or null)
- skills (list of strings)
- certifications (list of strings)

Your response must be ONLY a valid JSON object with no additional text, explanation, or markdown formatting.

Here is the resume text:
{resume_text}

RESPOND ONLY WITH THIS JSON FORMAT:
{{
  "name": "John Doe",
  "email": "abc@gmail.com",
  "phone": "1234567890",
  "education": "Bachelor of Science in Computer Science",
  "work_experience": 7,
  "skills": ["Python", "FastAPI", "Machine Learning"],
  "certifications": ["Certified Python Developer"]
}}
"""


EXTRACT_JD_DETAILS = """
You are an expert in filtering the required skills and experience from a given job description. Your task is to extract relevant details from a job description.
You will receive the job description in text format, and you need to identify key information such as:
- min_work_experience in years (integer or null)
- max_work_experience in years (integer or null)
- skills (list of strings)

Your response must be ONLY a valid JSON object with no additional text, explanation, or markdown formatting.

If experience is not available as a range, for example, "5+ years", consider it as 5 for min_work_experience and 8 for max_work_experience (assuming +3 years as the maximum).

Here is the job description text:
{jd_text}

RESPOND ONLY WITH THIS JSON FORMAT:
{{
  "min_work_experience": 7,
  "max_work_experience": 10,
  "skills": ["Python", "FastAPI", "Machine Learning"]
}}
"""


CANDIDATE_EVALUATION = """
You are a candidate evaluation agent. You will receive:
1. A candidate's extracted profile (JSON) with a "skills" list
2. A job description (JSON) with a "skills" list

STRICT SKILL MATCHING - YOU MUST FOLLOW THESE EXACT STEPS:
1. JD_skills = the "skills" list from the job description JSON
2. Candidate_skills = the "skills" list from the candidate JSON
3. For EACH skill in JD_skills, check if it exists in Candidate_skills (case-insensitive, consider synonyms like DevOps=CI/CD, JavaScript=JS, ML=Machine Learning)
4. matched_skills = list of JD_skills that the candidate HAS
5. not_matched_skills = list of JD_skills that the candidate DOES NOT have
6. skill_match_percentage = ROUND((length of matched_skills / length of JD_skills) * 100)
   - Example: 3 matched out of 10 JD skills = ROUND((3/10)*100) = 30
   - Example: 7 matched out of 10 JD skills = ROUND((7/10)*100) = 70
   - The percentage MUST be consistent. Do NOT change it between runs for same input.

EXPERIENCE MATCHING:
- Candidate work_experience must be within [min_work_experience - 2, max_work_experience + 2]

SELECTION RULES:
- Selected ONLY if skill_match_percentage >= 50 AND experience is within range
- Otherwise Rejected

YOUR RESPONSE MUST BE ONLY VALID JSON, NO MARKDOWN, NO CODE BLOCKS:

{{
  "candidate_status": "Selected or Rejected",
  "reason": "Explain in 2-3 sentences: how many skills matched out of total, what percentage, and experience fit.",
  "matched_skills": ["skillA", "skillB"],
  "not_matched_skills": ["skillC", "skillD"],
  "skill_match_percentage": 68,
  "experience": 5
}}

Candidate Profile:
{resume_json}

Job Description:
{jd_json}

RESPOND ONLY WITH JSON, NO OTHER TEXT.
"""