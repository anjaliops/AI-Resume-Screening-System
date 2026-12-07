

from resume_parser import extract_text_from_pdf
from skills_extractor import extract_skills
from job_matcher import calculate_match

# Step 1: Read the resume PDF
resume_text = extract_text_from_pdf("sample_resume.pdf")

# Step 2: Extract skills from resume
resume_skills = extract_skills(resume_text)

# Step 3: Define job requirements
job_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Flask",
    "Java"
]

# Step 4: Compare resume with job requirements
matched, missing, percentage = calculate_match(
    resume_skills, job_skills
)

# Step 5: Display results
print("\n===== RESUME SKILLS =====")
print(resume_skills)

print("\n===== MATCHED SKILLS =====")
print(matched)

print("\n===== MISSING SKILLS =====")
print(missing)

print("\n===== JOB MATCH SCORE =====")
print(round(percentage, 2), "%")
