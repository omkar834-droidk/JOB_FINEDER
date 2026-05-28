from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


def calculate_match(resume_skills, job_description):
    emb1 = model.encode([resume_skills])
    emb2 = model.encode([job_description])

    score = cosine_similarity(emb1, emb2)[0][0]

    return round(score * 100, 2)