import os
import json
import requests
import time
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_fixed
from models import AnnotatedJob

load_dotenv()
api_key = os.getenv("MISTRAL_API_KEY")
if not api_key:
    raise RuntimeError("⚠️ MISTRAL_API_KEY not found.")

MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"
MODEL = "mistral-large-latest"

@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def run_mistral_prompt(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(MISTRAL_API_URL, headers=headers, json=payload)
    try:
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError as http_err:
        print(f"⚠️ HTTP error from Mistral: {http_err} - {response.text}")
    except ValueError:
        print(f"⚠️ Invalid JSON from Mistral: {response.text}")
    return ""

def process_job(job):
    prompt = f"""
    Extract the following details from this job description and return a JSON object with these keys:
    tech_stack (as list), yoe_required, visa_sponsorship, security_clearance, education, summary.

    The 'summary' should be clear, professional, and no more than 150 words.

    Title: {job['title']}
    Company: {job['company']}
    Description: {job['description']}
    """

    try:
        output = run_mistral_prompt(prompt)
        if not output:
            raise ValueError("Empty output from Mistral.")
        data = json.loads(output)
        return AnnotatedJob(
            title=job['title'],
            company=job['company'],
            location=job['location'],
            description=job['description'],
            tech_stack=data.get("tech_stack", []),
            yoe_required=data.get("yoe_required", ""),
            visa_sponsorship=data.get("visa_sponsorship", ""),
            security_clearance=data.get("security_clearance", ""),
            education=data.get("education", ""),
            summary=data.get("summary", "")
        )
    except Exception as e:
        print(f"⚠️ Failed to process job: {job['title']} — {e}")
        return AnnotatedJob(
            title=job['title'],
            company=job['company'],
            location=job['location'],
            description=job['description'],
            tech_stack=[],
            yoe_required="",
            visa_sponsorship="",
            security_clearance="",
            education="",
            summary=""
        )

def process_jobs(jobs):
    return [process_job(job) for job in jobs]
