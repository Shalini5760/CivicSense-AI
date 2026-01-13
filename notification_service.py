import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_notification(complaint):
    """
    Send complaint notification via email (demo-safe)
    """

    sender_email = "your_email@gmail.com"
    receiver_email = "authority_email@gmail.com"

    subject = f"New Civic Complaint - Priority {complaint.get('priority')}"

    body = f"""
    New Complaint Received

    Category: {complaint.get('category')}
    Department: {complaint.get('department')}
    Priority: {complaint.get('priority')}
    Issue: {complaint.get('issue')}
    Expected Resolution: {complaint.get('resolution_time')} days
    """

    # 🔴 DEMO MODE (no real email sent)
    print("📧 EMAIL NOTIFICATION (SIMULATED)")
    print("To:", receiver_email)
    print("Subject:", subject)
    print(body)

    return True
