
from playwright.sync_api import sync_playwright
import pandas as pd


def scrape_linkedin_jobs(
    keyword="Data Scientist",
    locations=None
):

    if locations is None:
        locations = ["Pune"]

    jobs = []

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=True
        )

        page = browser.new_page()

        for location in locations:

            url = (
                "https://www.linkedin.com/jobs/search/"
                f"?keywords={keyword}"
                f"&location={location}"
                "&f_TPR=r86400"
            )

            page.goto(url)

            page.wait_for_timeout(5000)

            cards = page.query_selector_all(
                '.base-search-card'
            )

            for card in cards[:10]:

                try:

                    title = card.query_selector(
                        'h3'
                    ).inner_text()

                    company = card.query_selector(
                        'h4'
                    ).inner_text()

                    job_location = card.query_selector(
                        '.job-search-card__location'
                    ).inner_text()

                    time_posted = card.query_selector(
                        'time'
                    ).inner_text()

                    link = card.query_selector(
                        'a'
                    ).get_attribute('href')

                    description = (
                        f"{title} role at {company}"
                    )

                    jobs.append({

                        "platform": "LinkedIn",

                        "title": title,

                        "company": company,

                        "location": job_location,

                        "posted": time_posted,

                        "description": description,

                        "link": link
                    })

                except:
                    pass

        browser.close()

    return pd.DataFrame(jobs)

