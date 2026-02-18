import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def get_top_jobs(resume_embedding, job_embeddings, top_k=5):
    similarity_scores = cosine_similarity(resume_embedding, job_embeddings)[0]
    top_indices = np.argsort(similarity_scores)[::-1][:top_k]
    return top_indices, similarity_scores
