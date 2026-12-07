import html
import re
import smtplib
from datetime import datetime, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config import log


def build_email_html(
    body_html: str,
    title: str,
    subtitle: str,
    model_used: str,
    article_count: int,
) -> str:
    generated_at = datetime.now(timezone.utc).strftime("%d-%m-%Y %H:%M UTC")
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
</head>
<body style="margin:0; padding:0; background-color:#f4f6f9; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color:#1f2937; line-height:1.55;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#f4f6f9; padding:24px 12px;">
    <tr>
      <td align="center">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:680px; background-color:#ffffff; border-radius:12px; overflow:hidden; border:1px solid #e5e7eb;">
          <!-- Header -->
          <tr>
            <td style="background:linear-gradient(135deg, #0f172a 0%, #1e293b 100%); padding:24px 28px; color:#ffffff;">
              <div style="font-size:12px; font-weight:600; text-transform:uppercase; letter-spacing:0.08em; color:#93c5fd; margin-bottom:6px;">
                {html.escape(subtitle)}
              </div>
              <h1 style="margin:0; font-size:22px; font-weight:700; line-height:1.3; color:#ffffff;">
                {html.escape(title)}
              </h1>
              <div style="margin-top:10px; font-size:13px; color:#cbd5e1;">
                {article_count} bronartikelen geanalyseerd &bull; {html.escape(generated_at)}
              </div>
            </td>
          </tr>

          <!-- Content -->
          <tr>
            <td style="padding:24px 28px; font-size:15px; color:#1f2937;">
              {body_html}
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="background-color:#f8fafc; padding:16px 28px; border-top:1px solid #e5e7eb; font-size:12px; color:#64748b;">
              Automatisch gegenereerd met <strong>{html.escape(model_used)}</strong> via GitHub Actions.
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""


def send_digest_email(
    sender: str,
    password: str,
    recipient: str,
    subject: str,
    subtitle: str,
    body_html: str,
    model_used: str,
    article_count: int,
) -> None:
    full_html = build_email_html(
        body_html=body_html,
        title=subject,
        subtitle=subtitle,
        model_used=model_used,
        article_count=article_count,
    )

    plain_fallback = re.sub(r"<[^>]+>", " ", body_html)
    plain_fallback = re.sub(r"\s+", " ", plain_fallback).strip()

    log(f"HTML-e-mail voorbereiden voor {recipient}...")
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = recipient

    msg.attach(MIMEText(plain_fallback, "plain", "utf-8"))
    msg.attach(MIMEText(full_html, "html", "utf-8"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        log("Inloggen op Gmail SMTP...")
        server.login(sender, password)
        log("E-mail verzenden...")
        server.send_message(msg)
        log("E-mail succesvol verzonden!")