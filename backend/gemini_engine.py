
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")


def extract_skills(resume_text):

    skills_list = [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "TensorFlow",
        "Pandas",
        "NumPy",
        "NLP",
        "Power BI",
        "Java",
        "C++",
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    return found_skills

