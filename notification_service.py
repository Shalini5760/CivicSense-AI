import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_notification(complaint, user_email):
    sender_email = "shalinie5760@gmail.com"
    authority_email = "shalinie4235@gmail.com"

    app_password = "xovrzqhjxihmtekk"  # NO SPACES

    subject = f"New Civic Complaint - Priority {complaint['priority']}"

    body = f"""
New Complaint Received

Category: {complaint['category']}
Department: {complaint['department']}
Priority: {complaint['priority']}
Issue: {complaint['issue']}
Expected Resolution: {complaint['resolution_time']} days
"""

    try:
        # ---------- EMAIL TO AUTHORITY ----------
        msg_auth = MIMEMultipart()
        msg_auth["From"] = sender_email
        msg_auth["To"] = authority_email
        msg_auth["Subject"] = subject
        msg_auth.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg_auth)

        # ---------- CONFIRMATION EMAIL TO USER ----------
        if user_email:
            msg_user = MIMEMultipart()
            msg_user["From"] = sender_email
            msg_user["To"] = user_email
            msg_user["Subject"] = "Complaint Submitted Successfully"
            msg_user.attach(
                MIMEText(
                    "Your complaint has been successfully sent to the concerned authority.\n\nThank you for using CivicSense AI.",
                    "plain"
                )
            )
            server.send_message(msg_user)

        server.quit()
        print("✅ Emails sent successfully")
        return True

    except Exception as e:
        print("❌ Email sending failed:", e)
        return False
