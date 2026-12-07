

import re

def extract_skills(text):

    skills_list = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "MySQL",
        "Machine Learning",
        "Deep Learning",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Flask",
        "Django",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Power BI",
        "Excel",
        "Git"
    ]

    found_skills = []

    for skill in skills_list:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
