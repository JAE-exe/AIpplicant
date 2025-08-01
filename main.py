from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from scraper import scrape_all_sites
from processor import process_jobs
from database import get_db
from models import AnnotatedJobDB, AnnotatedJob
from sqlalchemy.orm import Session
from typing import List
import time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/jobs", response_model=List[AnnotatedJob])
def get_jobs(tech: str = "", visa: str = "", db: Session = Depends(get_db)):
    query = db.query(AnnotatedJobDB)
    if tech:
        query = query.filter(AnnotatedJobDB.tech_stack.contains([tech]))
    if visa:
        query = query.filter(AnnotatedJobDB.visa_sponsorship.ilike(f"%{visa}%"))
    return query.all()

@app.post("/scrape")
def scrape_and_store(db: Session = Depends(get_db)):
    jobs = scrape_all_sites()
    print(f"🕵️ Scraped {len(jobs)} jobs")

    # Continue only if jobs are found
    if not jobs:
        return {"message": "No jobs scraped."}

    batch_size = 5
    total_saved = 0

    for i in range(0, len(jobs), batch_size):
        chunk = jobs[i:i + batch_size]
        annotated = process_jobs(chunk)

        for job in annotated:
            db.add(AnnotatedJobDB(**job.dict()))
            time.sleep(1.5)  # avoid rate limit

        db.commit()
        total_saved += len(annotated)

    return {"message": f"{total_saved} jobs saved."}


    return {"message": f"{total_saved} jobs saved."}
