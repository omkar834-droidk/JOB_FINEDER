
import requests
from bs4 import BeautifulSoup
import pandas as pd


def scrape_indeed_jobs(
    keyword="Data Scientist",
    locations=None
):

    if locations is None:
        locations = ["Pune"]

    jobs = []

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    for location in locations:

        url = (
            "https://in.indeed.com/jobs"
            f"?q={keyword}"
            f"&l={location}"
            "&fromage=1"
        )

        response = requests.get(
            url,
            headers=headers
        )

        soup = BeautifulSoup(
            response.text,
            'html.parser'
        )

        cards = soup.find_all(
            'div',
            class_='job_seen_beacon'
        )

        for card in cards[:10]:

            try:

                title = card.find('h2').text.strip()

                company = card.find(
                    'span'
                ).text.strip()

                link = (
                    "https://in.indeed.com" +
                    card.find('a')['href']
                )

                jobs.append({

                    "platform": "Indeed",

                    "title": title,

                    "company": company,

                    "location": location,

                    "posted": "Today",

                    "description": (
                        f"{title} role at {company}"
                    ),

                    "link": link
                })

            except:
                pass

    return pd.DataFrame(jobs)

