# api/user_api.py
import hashlib
import os
from typing import Optional, Dict, List
from .file_manager import read_lines, write_lines, append_line

USERS_FILE = "users.txt"
# user format: user_id|name|email|phone|password_hash|salt

def _hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

def _generate_salt() -> str:
    return os.urandom(8).hex()

def _next_id(lines: List[str]) -> int:
    if not lines:
        return 1
    last = lines[-1].split("|")[0]
    try:
        return int(last) + 1
    except:
        # fallback: compute max id
        ids = [int(l.split("|")[0]) for l in lines if l.split("|")[0].isdigit()]
        return max(ids) + 1 if ids else 1

def add_user(name: str, email: str, phone: str, password: str) -> Dict:
    lines = read_lines(USERS_FILE)
    # check duplicate email
    for l in lines:
        parts = l.split("|")
        if parts[2].lower() == email.lower():
            return {"success": False, "msg": "Email already exists."}
    uid = _next_id(lines)
    salt = _generate_salt()
    pw_hash = _hash_password(password, salt)
    record = f"{uid}|{name}|{email}|{phone}|{pw_hash}|{salt}"
    append_line(USERS_FILE, record)
    return {"success": True, "msg": "User added.", "user_id": uid}

def list_users() -> List[Dict]:
    lines = read_lines(USERS_FILE)
    users = []
    for l in lines:
        uid, name, email, phone, pw, salt = l.split("|")
        users.append({"user_id": int(uid), "name": name, "email": email, "phone": phone})
    return users

def get_user_by_id(user_id: int) -> Optional[Dict]:
    lines = read_lines(USERS_FILE)
    for l in lines:
        uid, name, email, phone, pw, salt = l.split("|")
        if int(uid) == user_id:
            return {"user_id": int(uid), "name": name, "email": email, "phone": phone}
    return None

def update_user(user_id: int, name: Optional[str]=None, email: Optional[str]=None, phone: Optional[str]=None) -> Dict:
    lines = read_lines(USERS_FILE)
    updated = False
    new_lines = []
    for l in lines:
        uid, nm, em, ph, pw, salt = l.split("|")
        if int(uid) == user_id:
            if email:
                # check duplicate email
                for ol in lines:
                    ouid, onm, oem, oph, opw, osalt = ol.split("|")
                    if oem.lower() == email.lower() and int(ouid) != user_id:
                        return {"success": False, "msg": "Email already used by another user."}
            nm = name or nm
            em = email or em
            ph = phone or ph
            new_lines.append(f"{uid}|{nm}|{em}|{ph}|{pw}|{salt}")
            updated = True
        else:
            new_lines.append(l)
    if not updated:
        return {"success": False, "msg": "User not found."}
    write_lines(USERS_FILE, new_lines)
    return {"success": True, "msg": "User updated."}

def delete_user(user_id: int) -> Dict:
    lines = read_lines(USERS_FILE)
    new_lines = [l for l in lines if int(l.split("|")[0]) != user_id]
    if len(new_lines) == len(lines):
        return {"success": False, "msg": "User not found."}
    write_lines(USERS_FILE, new_lines)
    return {"success": True, "msg": "User deleted."}

def change_password(user_id: int, old_password: str, new_password: str) -> Dict:
    lines = read_lines(USERS_FILE)
    new_lines = []
    changed = False
    for l in lines:
        uid, nm, em, ph, pw, salt = l.split("|")
        if int(uid) == user_id:
            if pw != _hash_password(old_password, salt):
                return {"success": False, "msg": "Old password incorrect."}
            new_salt = _generate_salt()
            new_hash = _hash_password(new_password, new_salt)
            new_lines.append(f"{uid}|{nm}|{em}|{ph}|{new_hash}|{new_salt}")
            changed = True
        else:
            new_lines.append(l)
    if not changed:
        return {"success": False, "msg": "User not found."}
    write_lines(USERS_FILE, new_lines)
    return {"success": True, "msg": "Password changed."}

def authenticate(email: str, password: str) -> Dict:
    lines = read_lines(USERS_FILE)
    for l in lines:
        uid, nm, em, ph, pw, salt = l.split("|")
        if em.lower() == email.lower():
            if pw == _hash_password(password, salt):
                return {"success": True, "user_id": int(uid), "name": nm}
            else:
                return {"success": False, "msg": "Password incorrect."}
    return {"success": False, "msg": "Email not found."}
