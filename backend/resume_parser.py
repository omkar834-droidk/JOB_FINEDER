
from PyPDF2 import PdfReader


def extract_resume_text(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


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

