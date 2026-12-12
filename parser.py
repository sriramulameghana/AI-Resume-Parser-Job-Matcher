import re
from io import BytesIO

import docx
from pypdf import PdfReader


# Extract text from PDF and DOCX files
def extract_text(file):

    if file.name.endswith(".pdf"):
        pdf = PdfReader(BytesIO(file.getvalue()))

        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

        return text

    elif file.name.endswith(".docx"):
        document = docx.Document(
            BytesIO(file.getvalue())
        )

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    return ""


# Extract email address
def extract_email(text):

    email = re.findall(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        text
    )

    return email[0] if email else "Not found"


# Extract phone number
def extract_phone(text):

    phone = re.findall(
        r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)',
        text
    )

    return phone[0] if phone else "Not found"


# Extract technical skills
def extract_skills(text):

    skills_list = [
        "Python", "Java", "C", "C++",
        "HTML", "CSS", "JavaScript",
        "SQL", "MySQL", "Machine Learning",
        "Artificial Intelligence",
        "Data Science", "React",
        "Django", "Flask", "Pandas"
    ]

    found_skills = []

    for skill in skills_list:
        pattern = r'(?<!\w)' + re.escape(skill) + r'(?!\w)'

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
# Extract candidate name
def extract_name(text):

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    if lines:
        return lines[0]

    return "Not found"


# Extract education details
def extract_education(text):

    education_keywords = [
        "B.Tech", "B.E", "B.Sc", "B.Com",
        "BCA", "MCA", "M.Tech", "MBA",
        "Bachelor", "Master", "University",
        "College", "Degree", "Education"
    ]

    found = []

    for line in text.split("\n"):
        for keyword in education_keywords:
            if keyword.lower() in line.lower():
                found.append(line.strip())
                break

    return list(dict.fromkeys(found))


# Extract work experience
def extract_experience(text):

    experience_keywords = [
        "Experience", "Internship", "Intern",
        "Developer", "Engineer", "Manager",
        "Worked", "Company", "Employment"
    ]

    found = []

    for line in text.split("\n"):
        for keyword in experience_keywords:
            if keyword.lower() in line.lower():
                found.append(line.strip())
                break

    return list(dict.fromkeys(found))
def extract_education(text):
    education_keywords = [
        "B.Tech", "B.E", "B.Tech.",
        "M.Tech", "B.Sc", "M.Sc",
        "BCA", "MCA", "MBA",
        "Bachelor", "Master",
        "Intermediate", "12th", "10th",
        "Diploma"
    ]

    education = []

    for line in text.split("\n"):
        for keyword in education_keywords:
            if keyword.lower() in line.lower():
                education.append(line.strip())
                break

    return education
def extract_experience(text):

    lines = text.split("\n")
    experience = []
    found_section = False

    section_keywords = [
        "experience",
        "work experience",
        "professional experience",
        "employment history"
    ]

    stop_keywords = [
        "education",
        "skills",
        "projects",
        "certifications",
        "achievements"
    ]

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if any(keyword in line.lower() for keyword in section_keywords):
            found_section = True
            continue

        if found_section:
            if any(keyword in line.lower() for keyword in stop_keywords):
                break

            experience.append(line)

    return experience
def extract_projects(text):

    lines = text.split("\n")
    projects = []
    found_section = False

    section_keywords = [
        "projects",
        "academic projects",
        "personal projects",
        "key projects"
    ]

    stop_keywords = [
        "education",
        "experience",
        "work experience",
        "skills",
        "certifications",
        "achievements"
    ]

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if any(keyword in line.lower() for keyword in section_keywords):
            found_section = True
            continue

        if found_section:
            if any(keyword in line.lower() for keyword in stop_keywords):
                break

            projects.append(line)

    return projects