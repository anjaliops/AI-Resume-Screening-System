

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from resume_parser import extract_text_from_pdf
from skills_extractor import extract_skills
from job_matcher import calculate_match
from similarity import calculate_text_similarity
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    results = None
    error = None

    if request.method == "POST":

        file = request.files.get("resume")
        job_description = request.form.get("job_description", "")

        if not file or file.filename == "":
            error = "Please upload a resume PDF."

        elif not file.filename.lower().endswith(".pdf"):
            error = "Please upload a PDF file only."

        elif not job_description.strip():
            error = "Please enter a job description."

        else:

            filename = secure_filename(file.filename)

            if not filename:
                error = "Invalid filename."

            else:

                file_path = os.path.join(
                    app.config["UPLOAD_FOLDER"], filename
                )

                file.save(file_path)

                try:

                    # Extract resume text
                    resume_text = extract_text_from_pdf(file_path)

                    # Extract skills from resume
                    resume_skills = extract_skills(resume_text)

                    # Extract required skills from job description
                    job_skills = extract_skills(job_description)

                    # Compare skills
                    matched, missing, percentage = calculate_match(
                        resume_skills, job_skills
                    )
                    text_similarity = calculate_text_similarity(
                         resume_text, job_description
                    )

                    results = {
                        "resume_skills": resume_skills,
                        "job_skills": job_skills,
                        "matched_skills": matched,
                        "missing_skills": missing,
                        "percentage": round(percentage, 2),
                        "text_similarity": text_similarity
                    }
                    

                except Exception:
                    error = "Unable to read this PDF. Please upload a valid PDF."

                finally:

                    if os.path.exists(file_path):
                        os.remove(file_path)

    return render_template(
        "index.html",
        results=results,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
