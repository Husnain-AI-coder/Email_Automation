

# import os, csv
# from sendgrid import SendGridAPIClient, helpers
# from dotenv import load_dotenv
# from agents import function_tool
# # import ssl
# # import urllib3
# import certifi


# load_dotenv()

# # # Disable SSL warnings (for local testing)
# # urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# # ssl._create_default_https_context = ssl._create_unverified_context

# os.environ['SSL_CERT_FILE'] = certifi.where()


# def load_leads():
#     """Load leads automatically from data/leads.csv"""
#     csv_path = os.path.join("data", "leads.csv")
#     with open(csv_path, newline='', encoding='utf-8') as f:
#         return list(csv.DictReader(f))

# def build_email(sender, row, subject, template):
#     """Build a personalized email."""
#     body = template.format(name=row["name"], company=row["company"])
#     return helpers.mail.Mail(sender, row["email"], subject, body)

# @function_tool
# def send_emails(subject: str, body_template: str):
#     """Send personalized emails to all leads from data/leads.csv"""
#     sg = SendGridAPIClient(os.getenv("SENDGRID_API_KEY"))
#     leads = load_leads()

#     for row in leads:
#         msg = build_email("twosip193@gmail.com", row, subject, body_template)
#         sg.send(msg)
#         print(f"✅ Sent to {row['email']}")

#     return {"sent_count": len(leads)}



import os, csv, sqlite3
from sendgrid import SendGridAPIClient, helpers
from dotenv import load_dotenv
from agents import function_tool
import certifi

# Load environment variables and certs
load_dotenv()
os.environ["SSL_CERT_FILE"] = certifi.where()

def load_leads():
    """Load leads automatically from data/leads.csv."""
    csv_path = os.path.join("data", "leads.csv")
    if not os.path.exists(csv_path):
        print("❌ leads.csv not found in data/. Please add it first.")
        return []
    with open(csv_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def log_email(recipient_email, name, company, subject, status):
    """Log email details into existing sent_emails.db."""
    conn = sqlite3.connect("data/sent_emails.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO sent_emails (recipient_email, recipient_name, company, subject, status)
        VALUES (?, ?, ?, ?, ?)
    """, (recipient_email, name, company, subject, status))
    conn.commit()
    conn.close()

@function_tool
def send_emails(subject: str, body_template: str):
    """Send personalized emails and log them to the database."""
    sg = SendGridAPIClient(os.getenv("SENDGRID_API_KEY"))
    leads = load_leads()
    if not leads:
        return {"sent_count": 0, "status": "no leads found"}

    for row in leads:
        body = body_template.format(name=row["name"], company=row["company"])
        message = helpers.mail.Mail(
            from_email="twosip193@gmail.com",
            to_emails=row["email"],
            subject=subject,
            plain_text_content=body
        )
        try:
            sg.send(message)
            print(f"✅ Sent to {row['email']}")
            log_email(row["email"], row["name"], row["company"], subject, "sent")
        except Exception as e:
            print(f"❌ Failed to send to {row['email']}: {e}")
            log_email(row["email"], row["name"], row["company"], subject, "failed")

    return {"sent_count": len(leads)}
