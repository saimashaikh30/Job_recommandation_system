import pandas as pd

def load_datasets(resume_path, jd_path, max_jobs=100):
    resume_data = pd.read_csv(resume_path)
    jd_data = pd.read_csv(jd_path)

    resume_data = resume_data[["Resume_str"]].dropna()
    jd_data = jd_data[["Title", "Requirements", "Job.Description"]].head(max_jobs)

    resumes = resume_data["Resume_str"].tolist()
    job_titles = jd_data["Title"].tolist()
    job_descriptions = jd_data["Job.Description"].tolist()
    job_requirements = jd_data["Requirements"].tolist()

    return resumes, job_titles, job_descriptions, job_requirements
