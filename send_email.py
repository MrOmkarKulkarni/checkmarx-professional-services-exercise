import smtplib
from email.mime.text import MIMEText

sender = "your_email@gmail.com"
password = "YOUR_APP_PASSWORD"

receivers = [
    "receiver@example.com"
]

with open("summary.html", "r") as f:
    html_content = f.read()

msg = MIMEText(html_content, "html")

msg["Subject"] = "Checkmarx Scan Summary"
msg["From"] = sender
msg["To"] = ", ".join(receivers)

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

server.login(sender, password)

server.sendmail(sender, receivers, msg.as_string())

server.quit()

print("Email sent successfully")
