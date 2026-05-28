
import pandas as pd


def scrape_naukri_jobs(
    keyword="Data Scientist",
    locations=None
):

    jobs = [

        {
            "platform": "Naukri",

            "title": "AI Engineer",

            "company": "Infosys",

            "location": "Pune",

            "posted": "2 hours ago",

            "description": "AI Engineer role at Infosys",

            "link": "https://www.naukri.com/"
        },

        {
            "platform": "Naukri",

            "title": "ML Engineer",

            "company": "TCS",

            "location": "Mumbai",

            "posted": "5 hours ago",

            "description": "ML Engineer role at TCS",

            "link": "https://www.naukri.com/"
        }
    ]

    return pd.DataFrame(jobs)

