from fastapi import FastAPI
from scrapers.linkedin_scraper import scrape_linkedin_jobs

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Job Hunter Running"}


@app.get("/jobs")
def get_jobs(keyword: str):
    jobs = scrape_linkedin_jobs(keyword)
    return jobs.to_dict(orient='records')