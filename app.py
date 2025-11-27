from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import smtplib
from email.message import EmailMessage

app = FastAPI()

# For demo one user
USER_ID = 1

# Here we store SMTP config (in reality – DB/secret storage)
SMTP_CONFIGS = {}  # { user_id: {host, port, username, password, use_tls} }


# --------- 1) Model for SMTP settings ---------
class SmtpConfig(BaseModel):
    host: str
    port: int
    username: str
    password: str
    use_tls: bool = True


# --------- 2) Endpoint: save SMTP settings ---------
@app.post("/smtp/setup")
def setup_smtp(config: SmtpConfig):
    SMTP_CONFIGS[USER_ID] = config.dict()
    return {"status": "ok", "message": "SMTP config saved for current user"}


def get_smtp_config(user_id: int) -> dict:
    cfg = SMTP_CONFIGS.get(user_id)
    if not cfg:
        raise HTTPException(status_code=400, detail="SMTP config not set for user")
    return cfg


# --------- 3) Fixed email (address + content) ---------
FIXED_RECIPIENT = "example@example.com"
FIXED_SUBJECT = "Test via raw SMTP"
FIXED_BODY = "Hello! This is a fixed test email sent through raw SMTP from Python."


def build_fixed_email() -> EmailMessage:
    msg = EmailMessage()
    msg["To"] = FIXED_RECIPIENT
    msg["Subject"] = FIXED_SUBJECT
    msg.set_content(FIXED_BODY)
    return msg


# --------- 4) Endpoint: send fixed email via SMTP ---------
@app.post("/smtp/send-email")
def send_email_smtp():
    cfg = get_smtp_config(USER_ID)

    msg = build_fixed_email()

    # Connect to SMTP server
    try:
        with smtplib.SMTP(cfg["host"], cfg["port"]) as server:
            if cfg["use_tls"]:
                server.starttls()

            server.login(cfg["username"], cfg["password"])
            server.send_message(msg)

    except smtplib.SMTPException as e:
        raise HTTPException(status_code=500, detail=f"SMTP error: {e}")

    return {"status": "sent"}
