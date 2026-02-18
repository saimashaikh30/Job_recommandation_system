from utils.text_cleaner import clean_text
from utils.pdf_loader import load_resume_from_pdf
from utils.data_loader import load_datasets
from utils.recommender import get_top_jobs
from model.embedding_model import load_model



resumes, job_titles, job_descriptions, job_requirements = load_datasets(
    "data/Resume.csv",
    "data/Jd_data.csv",
    max_jobs=100
)

job_descriptions = [clean_text(jd) for jd in job_descriptions]
job_requirements = [clean_text(req) for req in job_requirements]

combined_jobs = [
    jd + " " + req for jd, req in zip(job_descriptions, job_requirements)
]


model = load_model()

print("Generating job embeddings...")
job_embeddings = model.encode(combined_jobs, show_progress_bar=True)



pdf_path = input("\nEnter full PDF resume file path: ")
user_resume = load_resume_from_pdf(pdf_path)
user_resume = clean_text(user_resume)

if user_resume.strip() == "":
    print("Resume text could not be extracted. Exiting.")
    exit()

resume_embedding = model.encode([user_resume])


top_indices, scores = get_top_jobs(resume_embedding, job_embeddings)



print("\n---------------------------------")
print(" TOP JOB RECOMMENDATIONS ")
print("-----------------------------------\n")

for rank, idx in enumerate(top_indices, start=1):
    print(f"Rank {rank}")
    print("Job Title:", job_titles[idx])
    print("Similarity Score:", round(scores[idx], 3))
    print("Job Description Snippet:")
    print(job_descriptions[idx][:300])
    print("-" * 60)
