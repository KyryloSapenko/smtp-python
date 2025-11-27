# SMTP Email Sender API

A FastAPI-based application for sending emails via SMTP protocol. This service allows you to configure SMTP settings and send emails programmatically through a RESTful API.

## 🚀 Features

- **SMTP Configuration Management**: Store and manage SMTP server settings
- **Secure Email Sending**: Support for TLS encryption
- **RESTful API**: Easy-to-use HTTP endpoints
- **FastAPI Framework**: Modern, fast, and well-documented API

## 📋 Prerequisites

- Python 3.7+
- FastAPI
- Pydantic
- Uvicorn (for running the server)

## 📦 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd smtp-python
```

2. Install dependencies:
```bash
pip install fastapi pydantic uvicorn
```

## ⚙️ Configuration

### Setting Up Gmail SMTP

To use Gmail as your SMTP provider, you need to configure the following settings:

#### Required SMTP Configuration Fields

When registering your SMTP configuration, you need to provide these fields:

| Field | Description | Example Value |
|-------|-------------|---------------|
| **host** | SMTP server address | `smtp.gmail.com` |
| **port** | SMTP server port (587 for TLS, 465 for SSL) | `587` |
| **username** | Your full Gmail email address | `example@example.com` |
| **password** | Gmail App Password (16 characters) | `xxxx xxxx xxxx xxxx` |
| **use_tls** | Enable TLS encryption (recommended) | `true` |

#### How to Get Gmail App Password

**Important**: You cannot use your regular Gmail password. You must generate an App Password:
[**official guide**](https://support.google.com/mail/answer/185833)

## 🏃 Running the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

## 📖 API Documentation

Once the server is running, you can access:
- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

## 🔌 API Endpoints

### 1. Configure SMTP Settings

**POST** `/smtp/setup`

Configure your SMTP server credentials.

**Request Body:**
```json
{
  "host": "smtp.gmail.com",
  "port": 587,
  "username": "your-email@gmail.com",
  "password": "your-app-password",
  "use_tls": true
}
```

**Response:**
```json
{
  "status": "ok",
  "message": "SMTP config saved for current user"
}
```

**Example using cURL:**
```bash
curl -X POST "http://localhost:8000/smtp/setup" \
  -H "Content-Type: application/json" \
  -d '{
    "host": "smtp.gmail.com",
    "port": 587,
    "username": "your-email@gmail.com",
    "password": "your-app-password",
    "use_tls": true
  }'
```

### 2. Send Email

**POST** `/smtp/send-email`

Sends a predefined test email to the configured recipient.

**Current Email Configuration:**
- **Recipient**: `example@example.com`
- **Subject**: `Test via raw SMTP`
- **Body**: `Hello! This is a fixed test email sent through raw SMTP from Python.`

**Response:**
```json
{
  "status": "sent"
}
```

**Example using cURL:**
```bash
curl -X POST "http://localhost:8000/smtp/send-email"
```

## 🔧 Usage Example

Complete workflow:

```bash
# 1. Start the server
uvicorn app:app --reload

# 2. Configure SMTP (in a new terminal)
curl -X POST "http://localhost:8000/smtp/setup" \
  -H "Content-Type: application/json" \
  -d '{
    "host": "smtp.gmail.com",
    "port": 587,
    "username": "your-email@gmail.com",
    "password": "abcd efgh ijkl mnop",
    "use_tls": true
  }'

# 3. Send an email
curl -X POST "http://localhost:8000/smtp/send-email"
```

## 🛠️ Customization

To modify the email content, edit these constants in `app.py`:

```python
FIXED_RECIPIENT = "your-recipient@example.com"
FIXED_SUBJECT = "Your custom subject"
FIXED_BODY = "Your custom email body content"
```