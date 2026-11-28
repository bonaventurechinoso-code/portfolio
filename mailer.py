"""
Transactional Email Dispatcher for Portfolio Contact Inquiries.
Supports Resend API, Standard SMTP (Gmail, Brevo, SendGrid, Amazon SES),
and Webhook forwarders with graceful fallback to persistent storage.
"""

import os
import smtplib
import urllib.request
import urllib.error
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

DEFAULT_RECIPIENT = "bonaventure.chinoso@gmail.com"


def is_email_provider_configured():
    """Returns True if any transactional email delivery provider is configured."""
    return bool(
        os.environ.get("RESEND_API_KEY") or
        os.environ.get("RESEND_KEY") or
        os.environ.get("BREVO_API_KEY") or
        (os.environ.get("SMTP_USER") and os.environ.get("SMTP_PASS")) or
        os.environ.get("CONTACT_WEBHOOK_URL") or
        os.environ.get("FORMSPREE_ID")
    )


def send_contact_email(name, email, subject, message, client_ip=None):
    """
    Dispatches contact inquiry email to Bonaventure Chinonso Mabia.
    Supports Resend API, Brevo REST API, Standard SMTP, and Webhooks.
    Collects diagnostics on any provider failures.
    
    Returns:
        dict: {
            "success": bool,
            "method": str,
            "error": str | None,
            "errors": list[str],
            "notice": str
        }
    """
    recipient = os.environ.get("CONTACT_RECIPIENT_EMAIL", DEFAULT_RECIPIENT).strip()
    clean_subject = f"[Portfolio Inquiry] {subject if subject else 'New Message'} - from {name}"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    errors = []

    # Plain text body
    text_content = (
        f"You received a new inquiry from your portfolio website.\n\n"
        f"Sender Name:    {name}\n"
        f"Sender Email:   {email}\n"
        f"Subject:        {subject if subject else 'General Inquiry'}\n"
        f"Received At:    {timestamp}\n"
        f"Client IP:      {client_ip or 'N/A'}\n\n"
        f"Message:\n"
        f"--------------------------------------------------\n"
        f"{message}\n"
        f"--------------------------------------------------\n\n"
        f"Reply directly to this email to reach {name} at {email}."
    )

    # HTML body
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8">
      <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #0f131c; color: #dfe2ee; margin: 0; padding: 24px; }}
        .card {{ background-color: #181c24; border: 1px solid #3e484f; border-radius: 12px; max-width: 600px; margin: 0 auto; overflow: hidden; }}
        .header {{ background-color: #1c2028; border-bottom: 1px solid #3e484f; padding: 20px 24px; }}
        .header h2 {{ color: #ffffff; margin: 0 0 6px 0; font-size: 18px; }}
        .header p {{ color: #8ed5ff; margin: 0; font-size: 13px; font-family: monospace; }}
        .body {{ padding: 24px; }}
        .field {{ margin-bottom: 16px; }}
        .field-label {{ color: #87929a; font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px; font-family: monospace; margin-bottom: 4px; }}
        .field-value {{ color: #ffffff; font-size: 14px; font-weight: 500; }}
        .message-box {{ background-color: #0f131c; border: 1px solid #3e484f; border-radius: 8px; padding: 16px; color: #dfe2ee; font-size: 14px; line-height: 1.6; white-space: pre-wrap; margin-top: 12px; }}
        .footer {{ border-top: 1px solid #3e484f; padding: 16px 24px; font-size: 12px; color: #87929a; text-align: center; }}
        .cta {{ display: inline-block; background-color: #4f46e5; color: #ffffff !important; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: 600; font-size: 13px; margin-top: 16px; }}
      </style>
    </head>
    <body>
      <div class="card">
        <div class="header">
          <h2>New Portfolio Inquiry</h2>
          <p>Verified Delivery · {timestamp}</p>
        </div>
        <div class="body">
          <div class="field">
            <div class="field-label">Sender</div>
            <div class="field-value">{name} &lt;<a href="mailto:{email}" style="color:#8ed5ff;">{email}</a>&gt;</div>
          </div>
          <div class="field">
            <div class="field-label">Subject</div>
            <div class="field-value">{subject if subject else 'General Engineering Opportunity'}</div>
          </div>
          <div class="field">
            <div class="field-label">Message Details</div>
            <div class="message-box">{message}</div>
          </div>
          <div style="margin-top: 24px; padding-top: 18px; border-top: 1px solid #3e484f;">
            <p style="color: #bdc8d1; font-size: 13px; margin: 0 0 10px 0;">
              To reply, hit <strong>Reply</strong> in your email client or click below:
            </p>
            <a class="cta" href="mailto:{email}" style="display: inline-block; background-color: #4f46e5; color: #ffffff !important; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: 600; font-size: 13px;">
              Reply to {email}
            </a>
          </div>
        </div>
        <div class="footer">
          Delivered from Portfolio Engine &bull; Client IP: {client_ip or 'N/A'}
        </div>
      </div>
    </body>
    </html>
    """

    # -------------------------------------------------------------------------
    # METHOD 1: Resend REST API (Recommended for Vercel Serverless - HTTPS)
    # -------------------------------------------------------------------------
    resend_api_key = os.environ.get("RESEND_API_KEY", "").strip() or os.environ.get("RESEND_KEY", "").strip()
    if resend_api_key:
        try:
            req_data = json.dumps({
                "from": os.environ.get("EMAIL_FROM", "Portfolio Contact <onboarding@resend.dev>"),
                "to": [recipient],
                "reply_to": email,
                "subject": clean_subject,
                "html": html_content,
                "text": text_content
            }).encode("utf-8")

            req = urllib.request.Request(
                "https://api.resend.com/emails",
                data=req_data,
                headers={
                    "Authorization": f"Bearer {resend_api_key}",
                    "Content-Type": "application/json",
                    "User-Agent": "Portfolio-Mailer/1.0"
                },
                method="POST"
            )

            with urllib.request.urlopen(req, timeout=10) as resp:
                resp_body = resp.read().decode("utf-8")
                return {"success": True, "method": "resend", "details": resp_body, "errors": []}
        except urllib.error.HTTPError as he:
            err_body = he.read().decode("utf-8", errors="ignore")
            errors.append(f"Resend HTTP {he.code}: {err_body}")
        except Exception as e:
            errors.append(f"Resend Error: {e}")

    # -------------------------------------------------------------------------
    # METHOD 2: Brevo (Sendinblue) REST API (HTTPS - Never blocked by firewall)
    # -------------------------------------------------------------------------
    brevo_api_key = os.environ.get("BREVO_API_KEY", "").strip()
    if brevo_api_key:
        try:
            sender_email = os.environ.get("BREVO_SENDER_EMAIL", recipient)
            req_data = json.dumps({
                "sender": {"name": "Portfolio Contact", "email": sender_email},
                "to": [{"email": recipient, "name": "Bonaventure Chinonso Mabia"}],
                "replyTo": {"email": email, "name": name},
                "subject": clean_subject,
                "htmlContent": html_content,
                "textContent": text_content
            }).encode("utf-8")

            req = urllib.request.Request(
                "https://api.brevo.com/v3/smtp/email",
                data=req_data,
                headers={
                    "api-key": brevo_api_key,
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                method="POST"
            )

            with urllib.request.urlopen(req, timeout=10) as resp:
                resp_body = resp.read().decode("utf-8")
                return {"success": True, "method": "brevo", "details": resp_body, "errors": []}
        except urllib.error.HTTPError as he:
            err_body = he.read().decode("utf-8", errors="ignore")
            errors.append(f"Brevo HTTP {he.code}: {err_body}")
        except Exception as e:
            errors.append(f"Brevo Error: {e}")

    # -------------------------------------------------------------------------
    # METHOD 3: Formspree / Webhook forwarder (HTTPS)
    # -------------------------------------------------------------------------
    webhook_url = os.environ.get("CONTACT_WEBHOOK_URL") or os.environ.get("FORMSPREE_URL")
    formspree_id = os.environ.get("FORMSPREE_ID")
    if not webhook_url and formspree_id:
        webhook_url = f"https://formspree.io/f/{formspree_id}"

    if webhook_url:
        try:
            hook_data = json.dumps({
                "name": name,
                "email": email,
                "_replyto": email,
                "subject": subject if subject else "Portfolio Inquiry",
                "message": message,
                "_client_ip": client_ip
            }).encode("utf-8")

            req = urllib.request.Request(
                webhook_url,
                data=hook_data,
                headers={"Content-Type": "application/json", "Accept": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                return {"success": True, "method": "webhook", "errors": []}
        except urllib.error.HTTPError as he:
            err_body = he.read().decode("utf-8", errors="ignore")
            errors.append(f"Webhook HTTP {he.code}: {err_body}")
        except Exception as e:
            errors.append(f"Webhook Error: {e}")

    # -------------------------------------------------------------------------
    # METHOD 4: Standard SMTP (Gmail, Brevo, SendGrid, Mailgun)
    # -------------------------------------------------------------------------
    smtp_host = os.environ.get("SMTP_HOST") or os.environ.get("MAIL_HOST")
    smtp_user = os.environ.get("SMTP_USER") or os.environ.get("MAIL_USERNAME")
    smtp_pass = os.environ.get("SMTP_PASS") or os.environ.get("MAIL_PASSWORD") or os.environ.get("GMAIL_APP_PASSWORD")

    if not smtp_host and smtp_user and "@gmail.com" in smtp_user:
        smtp_host = "smtp.gmail.com"

    if smtp_host and smtp_user and smtp_pass:
        try:
            smtp_port = int(os.environ.get("SMTP_PORT") or os.environ.get("MAIL_PORT") or 587)
            smtp_secure = os.environ.get("SMTP_SECURE", "false").lower() in ("true", "1", "yes")

            msg = MIMEMultipart("alternative")
            msg["Subject"] = clean_subject
            msg["From"] = f"{name} via Portfolio <{smtp_user}>"
            msg["To"] = recipient
            msg["Reply-To"] = email

            msg.attach(MIMEText(text_content, "plain", "utf-8"))
            msg.attach(MIMEText(html_content, "html", "utf-8"))

            if smtp_port == 465 or smtp_secure:
                server = smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=10)
            else:
                server = smtplib.SMTP(smtp_host, smtp_port, timeout=10)
                server.ehlo()
                server.starttls()
                server.ehlo()

            server.login(smtp_user, smtp_pass)
            server.sendmail(smtp_user, [recipient], msg.as_string())
            server.quit()
            return {"success": True, "method": "smtp", "host": smtp_host, "errors": []}
        except Exception as e:
            errors.append(f"SMTP Error: {e}")

    # If no provider environment variables were set at all
    if not (resend_api_key or brevo_api_key or webhook_url or (smtp_host and smtp_user and smtp_pass)):
        errors.append("No transactional email provider credentials configured on server.")

    # -------------------------------------------------------------------------
    # METHOD 5: Stored in Redis & Persistent Log (Safe fallback)
    # -------------------------------------------------------------------------
    return {
        "success": False,
        "method": "stored_locally",
        "errors": errors,
        "notice": (
            "Message saved to server inquiry log. Automated email dispatch is awaiting "
            "an email provider key (RESEND_API_KEY, BREVO_API_KEY, or SMTP_PASS) in the environment."
        )
    }
