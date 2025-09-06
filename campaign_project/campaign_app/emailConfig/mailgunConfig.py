import os
import requests
from dotenv import load_dotenv
load_dotenv()

def send_campaign_message(email_address, subject, html_content, plain_text_content):
    """
    Sends an email using the Mailgun API with both HTML and plain text content.
    """
    return requests.post(
        "https://api.mailgun.net/v3/sandboxec36392903564114a718c31c69b48f90.mailgun.org/messages",
        auth=("api", os.getenv('API_KEY')),
        data={"from": "Campaign Manager <postmaster@sandboxec36392903564114a718c31c69b48f90.mailgun.orgSend>",
              "to": email_address,
              "subject": subject,
              "text": plain_text_content,
              "html": html_content})



