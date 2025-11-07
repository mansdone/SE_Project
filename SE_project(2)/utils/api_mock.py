import json
import os

DATA_FILE = "utils/users.json"

def _load_users():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def _save_users(users):
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

def register_user(email, password):
    users = _load_users()
    if email in users:
        return False, "User already exists."
    users[email] = {"password": password}
    _save_users(users)
    return True, "Registration successful!"

def login_user(email, password):
    users = _load_users()
    if email not in users:
        return False, "User not found."
    if users[email]["password"] != password:
        return False, "Incorrect password."
    return True, "Login successful!"

def reset_password(email, new_password):
    users = _load_users()
    if email not in users:
        return False, "Email not registered."
    users[email]["password"] = new_password
    _save_users(users)
    return True, "Password reset successful!"
