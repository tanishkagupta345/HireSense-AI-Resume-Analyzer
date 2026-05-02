#Step 1 
import PyPDF2

file_path = r"C:\Users\Tanishka\OneDrive\Desktop\ResumeAnalyzer\resume.pdf"

def extract_text_from_pdf(file_path):
    text = ""
    
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        
        for page in reader.pages:
            text += page.extract_text()
    
    return text

resume_text = extract_text_from_pdf(file_path)

print(resume_text)

#Step 2.1: Text Cleaning
import re

def clean_text(text):
    text = text.lower()   # sab lowercase
    text = re.sub(r'[^a-zA-Z\s]', '', text)   # symbols remove
    text = re.sub(r'\s+', ' ', text)   # extra spaces remove
    return text

cleaned_text = clean_text(resume_text)

print("\nCleaned Text:\n")
print(cleaned_text)

#Step 2.2: Skill Extracting

skills_list = ["python", "java", "sql", "html", "css", "data analysis", "machine learning"]

def extract_skills(text, skills):
    found_skills = []
    
    for skill in skills:
        if skill in text:
            found_skills.append(skill)
    
    return found_skills

extracted_skills = extract_skills(cleaned_text, skills_list)

print("\nExtracted Skills:\n")
print(extracted_skills)

#Step 3.1: Job Description

job_description = """
Looking for a Data Science Intern with skills in Python, SQL, Machine Learning, and Data Analysis.
"""
#Step 3.2: Job skills extract

job_skills = extract_skills(job_description.lower(), skills_list)

print("\nJob Skills:\n")
print(job_skills)

#Step 3.3: Match Score calculate

def calculate_match(resume_skills, job_skills):
    matched = set(resume_skills) & set(job_skills)
    
    if len(job_skills) == 0:
        return 0, []
    
    score = (len(matched) / len(job_skills)) * 100
    
    return score, list(matched)

score, matched_skills = calculate_match(extracted_skills, job_skills)

print("\nMatch Score:\n")
print(str(score) + "%")

print("\nMatched Skills:\n")
print(matched_skills)

#Step 3.4: Missing skills

missing_skills = list(set(job_skills) - set(extracted_skills))

print("\nMissing Skills:\n")
print(missing_skills)
