"""File-backed user store for the prototype.

Passwords are stored as salted PBKDF2-SHA256 hashes, never in plain text.
"""
import hashlib
import hmac
import json
import os
import secrets

DATA_FILE = os.path.join(os.path.dirname(__file__), "users.json")
ITERATIONS = 200_000


def _hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt), ITERATIONS
    ).hex()
    return salt, digest


def _load_users():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_users(users):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4)


def register_user(email, password):
    users = _load_users()
    if email in users:
        return False, "User already exists."
    salt, digest = _hash_password(password)
    users[email] = {"salt": salt, "password_hash": digest}
    _save_users(users)
    return True, "Registration successful!"


def login_user(email, password):
    users = _load_users()
    user = users.get(email)
    if user is None or "password_hash" not in user:
        return False, "Invalid email or password."
    _, digest = _hash_password(password, user["salt"])
    if not hmac.compare_digest(digest, user["password_hash"]):
        return False, "Invalid email or password."
    return True, "Login successful!"


def reset_password(email, new_password):
    users = _load_users()
    if email not in users:
        return False, "Email not registered."
    salt, digest = _hash_password(new_password)
    users[email] = {"salt": salt, "password_hash": digest}
    _save_users(users)
    return True, "Password reset successful!"
