"""
Fixed versions of all buggy functions in bugs.py
"""

import os
import re


# ─── LOGIC BUGS ───────────────────────────────────────────────────────────────

def is_valid_user(is_active, is_verified):
    return is_active and is_verified


def is_admin(role):
    return role == "admin"


def get_last_item(items):
    return items[-1]


def get_full_name(first, last):
    return f"{last}, {first}"


def calculate_discount(price, discount_pct):
    return price * (1 - discount_pct / 100)


def get_unique_items(items):
    return list(set(items))


def find_max(numbers):
    max_val = max(numbers)
    return max_val


# ─── DATA HANDLING BUGS ───────────────────────────────────────────────────────

def get_username(user_dict):
    return user_dict["username"]


def parse_temperature(value_str):
    return float(value_str)


def normalize_username(username):
    return username.strip().lower()


def encode_message(message):
    return message.encode('utf-8')


def get_config_path(filename):
    return os.path.join("/etc/myapp", filename)


# ─── EXCEPTION HANDLING BUGS ──────────────────────────────────────────────────

def parse_int_safe(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def read_config(config_dict, key):
    try:
        return config_dict[key]
    except KeyError:
        return None


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def process_file(path):
    f = open(path, 'r')
    try:
        return f.read()
    except IOError:
        return None
    finally:
        f.close()


# ─── CONFIGURATION AND CONSTANTS BUGS ────────────────────────────────────────

def get_timeout():
    return 30


def match_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email, re.IGNORECASE))


# ─── API CONTRACT BUGS ────────────────────────────────────────────────────────

def get_active_users(users):
    active = [u for u in users if u.get("active")]
    if not active:
        return []
    return active


def add_tag(tag_list, tag):
    tag_list.append(tag)
    return tag_list


def validate_age(age):
    if age < 0 or age > 150:
        raise ValueError(f"Invalid age: {age}")
    return f"Age is {age}"


# ─── MISSING FUNCTIONALITY BUGS ──────────────────────────────────────────────

def create_user(name, email, role=None):
    if not name or not isinstance(name, str):
        raise ValueError("name must be a non-empty string")
    if not email or not isinstance(email, str):
        raise ValueError("email must be a non-empty string")
    if role is None:
        role = "viewer"
    return {"name": name, "email": email, "role": role}


def categorize_score(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    else:
        return 'F'


def get_http_status_message(code):
    messages = {
        200: "OK",
        201: "Created",
        400: "Bad Request",
        401: "Unauthorized",
        404: "Not Found",
        500: "Internal Server Error",
    }
    return messages.get(code, "Unknown")
