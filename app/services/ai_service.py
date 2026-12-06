
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing in .env file")

client = genai.Client(api_key=api_key)


def improve_resume(resume):
    prompt = f"""
You are a professional resume writing assistant.

Improve the following resume content.

PERSONAL DETAILS:
Name: {resume.name}
Email: {resume.email}
Phone: {resume.phone}
Location: {resume.location}
LinkedIn: {resume.linkedin}

PROFESSIONAL SUMMARY:
{resume.summary}

EDUCATION:
{json.dumps([item.model_dump() for item in resume.education])}

SKILLS:
{", ".join(resume.skills)}

EXPERIENCE:
{json.dumps([item.model_dump() for item in resume.experience])}

PROJECTS:
{json.dumps([item.model_dump() for item in resume.projects])}

REQUIREMENTS:
1. Improve the professional summary.
2. Improve project descriptions.
3. Improve experience descriptions.
4. Organize skills clearly.
5. Use professional resume language.
6. Do not invent achievements, qualifications or experience.
7. Preserve all original personal and education details.
8. Return valid JSON only.

Return this JSON structure:
{{
    "summary": "Improved summary",
    "skills": ["Skill 1", "Skill 2"],
    "experience": [
        {{
            "role": "Original role",
            "company": "Original company",
            "duration": "Original duration",
            "description": "Improved description"
        }}
    ],
    "projects": [
        {{
            "title": "Original title",
            "description": "Improved description",
            "technologies": ["Technology 1"]
        }}
    ]
}}
"""

    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "http_options": {
                "timeout": 60000
            }
        }
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return json.loads(response.text)

