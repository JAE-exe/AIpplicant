# AIpplicant

🧠 AI-Powered Job Scraper & Summarizer
This project is a full-stack application that automatically scrapes job listings from Indian job portals (like Naukri and TimesJobs), processes and annotates them using the Mistral AI API, and stores the results in a PostgreSQL database. It exposes a FastAPI backend with endpoints to scrape, process, and query job listings with filters like tech stack and visa sponsorship.

✨ Features
🔍 Scrapes job listings from Indian job boards

🤖 Uses Mistral LLM to extract:

Tech stack

Years of experience

Visa sponsorship info

Security clearance

Education required

Short summary (≤150 words)

🧾 Stores structured job data in PostgreSQL

⚡ FastAPI backend with:

POST /scrape to extract and annotate new listings

GET /jobs with filters (tech, visa)

🛡️ CORS enabled for frontend integration

🛠️ Stack
Python, FastAPI

PostgreSQL, SQLAlchemy

Mistral AI API

BeautifulSoup / requests for scraping

Optional: tenacity for retry logic, dotenv for API keys

