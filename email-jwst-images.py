# Email images

import smtplib, ssl
from email.mime.text import MIMEText  # New line

port = 465  # For SSL
password = "password here"

receiver_emails = ["cookiestechtips2023@gmail.com"]


# Create a secure SSL context
context = ssl.create_default_context()

email_html = open("image.html")
email_body = email_html.read()


msg = MIMEText(email_body, "html")  # New line
msg["Subject"] = "JWST Images Are Ready"

for receiver_email in receiver_emails:

    with smtplib.SMTP_SSL("smtp.gmail.com", port, context=context) as server:
        server.login("cookiestechtips2023@gmail.com", password)
        server.sendmail(
            "cookiestechtips2023@gmail.com", receiver_email, msg.as_string()
        )


# End of code
