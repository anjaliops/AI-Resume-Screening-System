

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_text_similarity(resume_text, job_description):

    documents = [resume_text, job_description]

    # Convert text into numerical vectors
    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform(documents)

    # Calculate cosine similarity
    similarity = cosine_similarity(vectors[0], vectors[1])

    # Convert score into percentage
    percentage = similarity[0][0] * 100

    return round(percentage, 2)
