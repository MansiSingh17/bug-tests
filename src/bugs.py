"""
Collection of all bug types the agent should handle.
Each function has a deliberately introduced bug.
"""

import os
import re


# ─── LOGIC BUGS ───────────────────────────────────────────────────────────────

def is_valid_user(is_active, is_verified):
    """User is valid if active AND verified."""
    # BUG: should be 'and', not 'or'
    return is_active or is_verified


def is_admin(role):
    """Return True if role is not admin."""
    # BUG: condition is inverted, should be: return role == "admin"
    return not role == "admin"


def get_last_item(items):
    """Return the last item in the list."""
    # BUG: should be [-1] not [0]
    return items[0]


def get_full_name(first, last):
    """Return full name as 'last, first'."""
    # BUG: wrong order, should be last - first
    return f"{first}, {last}"


def calculate_discount(price, discount_pct):
    """Return price after discount."""
    # BUG: wrong order of operations, should be price * (1 - discount_pct/100)
    return price - discount_pct / 100


def get_unique_items(items):
    """Return list with duplicates removed, original list unchanged."""
    # BUG: mutates input, should use list(set(items))
    items.sort()
    return list(set(items))


def find_max(numbers):
    """Return the maximum number."""
    # BUG: missing return statement
    max_val = max(numbers)


# ─── DATA HANDLING BUGS ───────────────────────────────────────────────────────

def get_username(user_dict):
    """Return username from user dict."""
    # BUG: wrong key, should be 'username' not 'name'
    return user_dict["name"]


def parse_temperature(value_str):
    """Parse temperature string to number. Temperatures can be decimals."""
    # BUG: should be float() not int()
    return int(value_str)


def normalize_username(username):
    """Normalize username for comparison (strip whitespace, lowercase)."""
    # BUG: missing strip(), should be username.strip().lower()
    return username.lower()


def encode_message(message):
    """Return message as UTF-8 bytes."""
    # BUG: returns str not bytes, should be message.encode('utf-8')
    return message


def get_config_path(filename):
    """Build config file path in a cross-platform way."""
    # BUG: hardcoded separator, should use os.path.join
    return "/etc/myapp/" + filename


# ─── EXCEPTION HANDLING BUGS ──────────────────────────────────────────────────

def parse_int_safe(value):
    """Parse integer, return None on failure."""
    try:
        return int(value)
    except:
        # BUG: bare except swallows everything including KeyboardInterrupt
        return None


def read_config(config_dict, key):
    """Read config value, return None if missing."""
    try:
        return config_dict[key]
    except Exception:
        # BUG: should catch KeyError specifically
        return None


def safe_divide(a, b):
    """Divide a by b, return None if division by zero."""
    try:
        return a / b
    except TypeError:
        # BUG: wrong exception type, should be ZeroDivisionError
        return None


def process_file(path):
    """Read file contents. Always close file even on error."""
    f = open(path, 'r')
    try:
        return f.read()
    except IOError:
        return None
    # BUG: missing finally: f.close()


# ─── CONFIGURATION AND CONSTANTS BUGS ────────────────────────────────────────

def get_timeout():
    """Return default request timeout in seconds."""
    # BUG: should be 30, not 0
    return 0


def match_email(email):
    """Return True if email matches pattern (case-insensitive)."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    # BUG: missing re.IGNORECASE flag
    return bool(re.match(pattern, email))


# ─── API CONTRACT BUGS ────────────────────────────────────────────────────────

def get_active_users(users):
    """Return list of active users. Never returns None."""
    active = [u for u in users if u.get("active")]
    if not active:
        # BUG: should return [] not None
        return None
    return active


def add_tag(tag_list, tag):
    """Add tag to list and return the updated list."""
    tag_list.append(tag)
    # BUG: missing return tag_list


def validate_age(age):
    """Age must be between 0 and 150. Raise ValueError if not."""
    # BUG: validation happens after use — should validate first
    if age < 0:
        raise ValueError(f"Invalid age: {age}")
    result = f"Age is {age}"
    if age > 150:
        raise ValueError(f"Invalid age: {age}")
    return result


# ─── MISSING FUNCTIONALITY BUGS ──────────────────────────────────────────────

def create_user(name, email, role=None):
    """
    Create user dict. Validates that name and email are non-empty strings.
    role defaults to 'viewer' if not provided.
    """
    # BUG: docstring says validate name/email but validation is missing
    # BUG: docstring says role defaults to 'viewer' but no default applied
    return {"name": name, "email": email, "role": role}


def categorize_score(score):
    """
    Categorize score:
    90-100 -> 'A'
    80-89  -> 'B'
    70-79  -> 'C'
    below 70 -> 'F'
    """
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    # BUG: missing else branch, returns None for scores below 70


def get_http_status_message(code):
    """Return human-readable message for HTTP status code."""
    messages = {
        200: "OK",
        201: "Created",
        400: "Bad Request",
        401: "Unauthorized",
        404: "Not Found",
        # BUG: 500 is missing, should be 500: "Internal Server Error"
    }
    return messages.get(code, "Unknown")
