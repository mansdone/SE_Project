import json
import os
from datetime import datetime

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
    users[email] = {
        "password": password,
        "social_accounts": []
    }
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

def connect_social_account(email, platform, username, password):
    users = _load_users()
    if email not in users:
        return False, "User not found."
    
    # Initialize social_accounts if it doesn't exist
    if "social_accounts" not in users[email]:
        users[email]["social_accounts"] = []
    
    # Check if platform is already connected
    for account in users[email]["social_accounts"]:
        if account["platform"] == platform:
            return False, f"{platform} account is already connected."
    
    # Add new social account
    users[email]["social_accounts"].append({
        "platform": platform,
        "username": username,
        "connected_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "is_active": True
    })
    
    _save_users(users)
    return True, f"{platform} account successfully connected!"

def disconnect_social_account(email, platform):
    users = _load_users()
    if email not in users:
        return False, "User not found."
    
    if "social_accounts" not in users[email]:
        return False, "No social accounts found."
    
    for account in users[email]["social_accounts"]:
        if account["platform"] == platform:
            users[email]["social_accounts"].remove(account)
            _save_users(users)
            return True, f"{platform} account successfully disconnected!"
    
    return False, f"No {platform} account found."

def get_connected_accounts(email):
    users = _load_users()
    if email not in users:
        return []
    
    return users[email].get("social_accounts", [])
