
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

# ---------------- PAGE ---------------- #

st.set_page_config(
    page_title="AI Job Hunter",
    layout="wide"
)

# ---------------- TITLE ---------------- #

st.title("🤖 AI Job Hunter Agent")

st.markdown(
    "Find latest jobs from LinkedIn, Indeed & Naukri 🚀"
)

# ---------------- INPUTS ---------------- #

keyword = st.text_input(
    "💼 Enter Job Role",
    "Data Scientist"
)

locations = st.text_input(
    "📍 Enter Locations",
    "Pune, Mumbai, Bangalore"
)

location_list = [
    loc.strip()
    for loc in locations.split(",")
]

user_email = st.text_input(
    "📧 Enter Your Email"
)

if user_email:

    with open(
        "user_email.txt",
        "w"
    ) as f:

        f.write(user_email)

resume = st.file_uploader(
    "📄 Upload Resume",
    type=['pdf']
)

# ---------------- BUTTON ---------------- #

if st.button("🚀 Find Jobs"):

    # ---------- RESUME ---------- #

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

        linkedin_df = scrape_linkedin_jobs(
            keyword,
            location_list
        )

        indeed_df = scrape_indeed_jobs(
            keyword,
            location_list
        )

        naukri_df = scrape_naukri_jobs(
            keyword,
            location_list
        )

        df = pd.concat([
            linkedin_df,
            indeed_df,
            naukri_df
        ], ignore_index=True)

    # ---------- TOTAL ---------- #

    st.subheader(
        f"🔥 Total Jobs Found: {len(df)}"
    )

    # ---------- JOB CARDS ---------- #

    for index, row in df.iterrows():

        with st.container(border=True):

            st.subheader(
                row['title']
            )

            st.write(
                "🌐 Platform:",
                row['platform']
            )

            st.write(
                "🏢 Company:",
                row['company']
            )

            st.write(
                "📍 Location:",
                row['location']
            )

            st.write(
                "⏰ Posted:",
                row['posted']
            )

            st.write(
                "📝 Description:",
                row['description']
            )

            st.link_button(
                "🚀 Apply",
                row['link']
            )

            st.divider()

# ---------------- FOOTER ---------------- #

st.markdown("---")

st.caption(
    "Built with ❤️ using AI + Streamlit + Playwright"
)
