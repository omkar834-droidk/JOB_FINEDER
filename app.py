
import os

# ---------- PLAYWRIGHT FIX ---------- #

os.system("playwright install chromium")

# ---------- IMPORTS ---------- #

import streamlit as st
import pandas as pd

from scrapers.linkedin_scraper import (
    scrape_linkedin_jobs
)

from scrapers.indeed_scraper import (
    scrape_indeed_jobs
)

from scrapers.naukri_scraper import (
    scrape_naukri_jobs
)

from backend.resume_parser import (
    extract_resume_text,
    extract_skills
)

# ---------- PAGE CONFIG ---------- #

st.set_page_config(
    page_title="AI Job Hunter",
    layout="wide"
)

# ---------- TITLE ---------- #

st.title("🤖 AI Job Hunter Agent")

st.markdown(
    """
Search latest jobs from:

✅ LinkedIn  
✅ Indeed  
✅ Naukri
"""
)

# ---------- INPUTS ---------- #

keyword = st.text_input(
    "💼 Enter Job Role",
    "Data Scientist"
)

locations = st.text_input(
    "📍 Enter Locations (comma separated)",
    "Pune, Mumbai, Bangalore"
)

location_list = [
    loc.strip()
    for loc in locations.split(",")
]

user_email = st.text_input(
    "📧 Enter Your Email"
)

# ---------- SAVE EMAIL ---------- #

if user_email:

    with open(
        "user_email.txt",
        "w"
    ) as f:

        f.write(user_email)

# ---------- RESUME ---------- #

resume = st.file_uploader(
    "📄 Upload Resume",
    type=['pdf']
)

# ---------- BUTTON ---------- #

if st.button("🚀 Find Jobs"):

    # ---------- RESUME PROCESS ---------- #

    if resume:

        with open(
            "temp_resume.pdf",
            "wb"
        ) as f:

            f.write(
                resume.getbuffer()
            )

        text = extract_resume_text(
            "temp_resume.pdf"
        )

        skills = extract_skills(text)

        st.success(
            f"✅ Skills Found: {skills}"
        )

    # ---------- SCRAPING ---------- #

    with st.spinner(
        "🔍 Searching Latest Jobs..."
    ):

        try:

            linkedin_df = scrape_linkedin_jobs(
                keyword,
                location_list
            )

        except:

            linkedin_df = pd.DataFrame()

        try:

            indeed_df = scrape_indeed_jobs(
                keyword,
                location_list
            )

        except:

            indeed_df = pd.DataFrame()

        try:

            naukri_df = scrape_naukri_jobs(
                keyword,
                location_list
            )

        except:

            naukri_df = pd.DataFrame()

        # ---------- COMBINE ---------- #

        df = pd.concat([
            linkedin_df,
            indeed_df,
            naukri_df
        ], ignore_index=True)

    # ---------- TOTAL ---------- #

    st.subheader(
        f"🔥 Total Jobs Found: {len(df)}"
    )

    # ---------- NO JOBS ---------- #

    if len(df) == 0:

        st.warning(
            "No jobs found 😅"
        )

    # ---------- JOB CARDS ---------- #

    for index, row in df.iterrows():

        with st.container(border=True):

            st.subheader(
                row.get(
                    'title',
                    'No Title'
                )
            )

            st.write(
                "🌐 Platform:",
                row.get(
                    'platform',
                    'Unknown'
                )
            )

            st.write(
                "🏢 Company:",
                row.get(
                    'company',
                    'Unknown'
                )
            )

            st.write(
                "📍 Location:",
                row.get(
                    'location',
                    'Unknown'
                )
            )

            st.write(
                "⏰ Posted:",
                row.get(
                    'posted',
                    'Recently'
                )
            )

            st.write(
                "📝 Description:",
                row.get(
                    'description',
                    'No Description'
                )
            )

            st.link_button(
                "🚀 Apply Now",
                row.get(
                    'link',
                    'https://linkedin.com'
                )
            )

            st.divider()

# ---------- FOOTER ---------- #

st.markdown("---")

st.caption(
    "Built with ❤️ using Python, Streamlit, Playwright & AI"
)

