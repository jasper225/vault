import json
import secrets
import string
from typing import Dict, Optional

DATA_FILE = "data.json"

def load_data(filename=DATA_FILE):
    try:
        with open(filename) as f:
            return json.load(f)["passwords"]
    except FileNotFoundError:
        return {}

def save_data(passwords, filename=DATA_FILE):
    data = {
        "passwords": passwords
    }
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def add_password(passwords, name, pwd):
    name = name.lower()
    passwords[name] = pwd
def make_password(length: int,
                  include_letters: bool = True,
                  include_numbers: bool = True,
                  include_symbols: bool = True) -> str:
    if length <= 0:
        raise ValueError("length must be > 0")

    pool = ""
    if include_letters:
        pool += string.ascii_letters
    if include_numbers:
        pool += string.digits
    if include_symbols:
        pool += "!@#$%^&*+=?"

    if not pool:
        raise ValueError("At least one character type must be selected")

    return ''.join(secrets.choice(pool) for _ in range(length))


def generate_password(passwords: Dict[str, str], name: str, length: int,
                      include_letters: bool = True,
                      include_numbers: bool = True,
                      include_symbols: bool = True) -> str:
    """Generate a password and store it in `passwords` under `name`.

    Returns the generated password string.
    """
    name = name.lower()
    pwd = make_password(length, include_letters, include_numbers, include_symbols)
    passwords[name] = pwd
    return pwd


def delete_password(passwords, name, pwd):
    name = name.lower()
    if name in passwords:
        del passwords[name]

def change_password(passwords, name, pwd, new_pwd):
    name = name.lower()
    passwords[name] = new_pwd

def view_passwords(passwords, name=None):
    if name:
        return passwords.get(name.lower())
    return passwords