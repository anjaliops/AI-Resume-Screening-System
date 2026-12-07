

from resume_parser import extract_text_from_pdf
from skills_extractor import extract_skills

# Extract text from the PDF
text = extract_text_from_pdf("sample_resume.pdf")

# Extract skills from the resume text
skills = extract_skills(text)

# Display the extracted text
print("\n----- RESUME TEXT -----")
print(text)

# Display detected skills
print("\n----- DETECTED SKILLS -----")
print(skills)
