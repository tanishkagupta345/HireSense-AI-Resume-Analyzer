import streamlit as st
import PyPDF2
import re

# Extract text
def extract_text_from_pdf(file):
    text = ""
    reader = PyPDF2.PdfReader(file)
    for page in reader.pages:
        text += page.extract_text()
    return text

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text

# Skills list
skills_list = ["python", "java", "sql", "html", "css", "data analysis", "machine learning"]

# Extract skills
def extract_skills(text, skills):
    return [skill for skill in skills if skill in text]

# Match score
def calculate_match(resume_skills, job_skills):
    matched = set(resume_skills) & set(job_skills)
    if len(job_skills) == 0:
        return 0, []
    score = (len(matched) / len(job_skills)) * 100
    return score, list(matched)

# UI
st.title("HireSense AI - Resume Analyzer")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")
job_description = st.text_area("Enter Job Description")

if uploaded_file is not None and job_description:
    resume_text = extract_text_from_pdf(uploaded_file)
    cleaned_text = clean_text(resume_text)

    resume_skills = extract_skills(cleaned_text, skills_list)
    job_skills = extract_skills(job_description.lower(), skills_list)

    score, matched = calculate_match(resume_skills, job_skills)
    missing = list(set(job_skills) - set(resume_skills))

    st.subheader("Match Score")
    st.write(f"{score:.2f}%")

    st.subheader("Matched Skills")
    st.write(matched)

    st.subheader("Missing Skills")
    st.write(missing)