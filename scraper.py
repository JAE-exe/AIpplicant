import requests
from bs4 import BeautifulSoup

def scrape_naukri_jobs():
    url = "https://www.naukri.com/jobs-in-india"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    jobs = []
    for card in soup.select("article.jobTuple"):
        title = card.select_one("a.title")
        company = card.select_one("a.subTitle")
        description = card.get_text()
        if title and company:
            jobs.append({
                "title": title.get_text(strip=True),
                "company": company.get_text(strip=True),
                "location": "India",
                "description": description
            })
    return jobs

def scrape_timesjobs():
    url = "https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    jobs = []
    for job in soup.select(".job-bx"):
        title_tag = job.select_one("h2 a")
        company_tag = job.select_one(".comp-name")
        if title_tag and company_tag:
            jobs.append({
                "title": title_tag.get_text(strip=True),
                "company": company_tag.get_text(strip=True),
                "location": "India",
                "description": job.get_text(strip=True)
            })
    return jobs

def scrape_all_sites():
    return scrape_naukri_jobs() + scrape_timesjobs()
