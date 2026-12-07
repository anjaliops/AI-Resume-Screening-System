

from similarity import calculate_text_similarity

resume_text = """
Python developer with knowledge of SQL, Machine Learning,
Pandas, NumPy, Flask and data analysis.
"""

job_description = """
We need a Python developer skilled in SQL, Machine Learning,
Pandas, NumPy and Flask.
"""

score = calculate_text_similarity(
    resume_text, job_description
)

print("Text Similarity Score:", score, "%")
