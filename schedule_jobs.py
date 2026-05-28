
import schedule
import time

from send_mail import send_email


def check_jobs():

    with open(
        "user_email.txt",
        "r"
    ) as f:

        receiver_email = f.read()

    subject = "🔥 New AI Jobs Found"

    body = """
New jobs found on LinkedIn, Indeed & Naukri 🚀

Check your AI Job Hunter dashboard now.
"""

    send_email(
        subject,
        body,
        receiver_email
    )

    print("✅ Job Alert Sent")


schedule.every(1).hours.do(
    check_jobs
)

while True:

    schedule.run_pending()

    time.sleep(1)

