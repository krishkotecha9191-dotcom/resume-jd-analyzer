
import os
import json
from google import genai
from google.genai import types

# Set your API key in your terminal: export GEMINI_API_KEY="your_key_here"
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are an expert technical recruiter and ATS analyzer.
Your job is to compare a candidate's Resume against a Job Description (JD).

STRICT RULES:
1. Only extract skills explicitly present in the resume. Do NOT assume or invent skills.
2. Score strictly from 0 to 100 based on required skills, tools, and relevant experience.
3. Return ONLY valid JSON matching the exact schema below. No markdown backticks, no extra commentary.

JSON SCHEMA:
{
  "match_score": <integer 0-100>,
  "matching_skills": [<list of strings>],
  "missing_skills": [<list of strings>],
  "strengths": [<list of 2 short strings>],
  "improvement_tips": [<list of 3 actionable suggestions>]
}
"""

def analyze_resume(resume_text: str, jd_text: str) -> dict:
    user_content = f"### JOB DESCRIPTION:\n{jd_text}\n\n### RESUME:\n{resume_text}"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_content,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.1,
            response_mime_type="application/json"
        )
    )
    return json.loads(response.text)

if __name__ == "__main__":
    sample_jd = """
    AI Prompt Engineering Intern: Looking for a student who knows Python, 
    LLM prompt design (few-shot, CoT), JSON structured outputs, and basic Git.
    """
    sample_resume = """
    Krish Kotecha - Diploma in IT student at GCET.
    Skills: Python, SQL, HTML, OOP, DBMS, Data Structures.
    Built coding event formats: Debug Sprint and Blind Coding.
    """

    result = analyze_resume(sample_resume, sample_jd)
    print(json.dumps(result, indent=2))
