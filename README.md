# Social Media Management System: Auth Module

The user account module for a team Software Engineering project at PES
University: registration, login, password reset and a session-gated dashboard,
built with Streamlit.

## Features

- Registration with email-format and password-length validation
- Login with salted PBKDF2-SHA256 password hashing and constant-time comparison
- Password reset
- Session-based routing: signed-out users always land on the login page

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Accounts are stored in `utils/users.json`, which is created on first
registration and git-ignored.

## Structure

```
app.py               session setup and page routing
_pages/              registration, login, password reset, dashboard
utils/api_mock.py    file-backed user store (stand-in for the real backend API)
utils/validators.py  email and password checks
```

## Scope

This is a prototype of one module. The file-based store stands in for the
team's backend, and password reset doesn't verify email ownership yet; a real
deployment would send a one-time reset link.
