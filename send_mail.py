
import smtplib

from email.mime.text import MIMEText


def send_email(
    subject,
    body,
    receiver_email
):

    sender_email = "YOUR_EMAIL@gmail.com"

    app_password = "YOUR_APP_PASSWORD"

    msg = MIMEText(body)

    msg['Subject'] = subject

    msg['From'] = sender_email

    msg['To'] = receiver_email

    server = smtplib.SMTP(
        'smtp.gmail.com',
        587
    )

    server.starttls()

    server.login(
        sender_email,
        app_password
    )

    server.send_message(msg)

    server.quit()

    print("✅ Email Sent!")
