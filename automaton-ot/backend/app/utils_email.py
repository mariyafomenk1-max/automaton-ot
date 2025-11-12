import os
import smtplib
from email.message import EmailMessage

SMTP_HOST = os.getenv('SMTP_HOST')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
SMTP_USER = os.getenv('SMTP_USER')
SMTP_PASS = os.getenv('SMTP_PASS')
FROM_ADDR = os.getenv('FROM_ADDR', 'noreply@automaton.local')
ADMIN_EMAIL = os.getenv('ADMIN_EMAIL', 'admin@automaton.local')

def send_notification_new_request(request_obj):
    if not SMTP_HOST:
        print('SMTP not configured — skipping email (debug).')
        print(f'New request: {request_obj.id} {request_obj.fullname} {request_obj.email}')
        return

    msg = EmailMessage()
    msg['Subject'] = f'Новая заявка #{request_obj.id}'
    msg['From'] = FROM_ADDR
    msg['To'] = ADMIN_EMAIL
    body = f"Новая заявка:\n\nID: {request_obj.id}\nФИО: {request_obj.fullname}\nОрганизация: {request_obj.organization}\nКурс: {request_obj.course}\nEmail: {request_obj.email or '-'}\nТелефон: {request_obj.phone or '-'}"
    msg.set_content(body)
    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            if SMTP_USER and SMTP_PASS:
                server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
    except Exception as e:
        print('Failed to send email:', e)
