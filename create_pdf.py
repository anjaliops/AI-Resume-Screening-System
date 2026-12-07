

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

doc = SimpleDocTemplate("sample_resume.pdf")
styles = getSampleStyleSheet()

content = [
    Paragraph("Sample Resume", styles["Title"]),
    Spacer(1, 20),
    Paragraph("Alex Johnson", styles["Heading2"]),
    Paragraph("Email: alex.johnson@example.com", styles["Normal"]),
    Spacer(1, 15),
    Paragraph("Career Objective", styles["Heading2"]),
    Paragraph("Entry-level software developer interested in Python and Machine Learning.", styles["Normal"]),
    Spacer(1, 15),
    Paragraph("Technical Skills", styles["Heading2"]),
    Paragraph("Python, SQL, MySQL, Pandas, NumPy, Scikit-learn, Flask, HTML, CSS", styles["Normal"]),
    Spacer(1, 15),
    Paragraph("Education", styles["Heading2"]),
    Paragraph("B.Tech Computer Science and Engineering, Example University, 2022-2026", styles["Normal"]),
    Spacer(1, 15),
    Paragraph("Projects", styles["Heading2"]),
    Paragraph("Customer Segmentation using K-Means Clustering.", styles["Normal"]),
]

doc.build(content)

print("PDF created successfully!")
