# api/security_api.py
from .file_manager import append_line, read_lines, write_lines
from .user_api import authenticate, get_user_by_id
import datetime

LOGS_FILE = "logs.txt"
# log format: log_id|user_id|action|timestamp|ip(optional)

def _next_id(lines):
    if not lines:
        return 1
    last = lines[-1].split("|")[0]
    try:
        return int(last) + 1
    except:
        ids = [int(l.split("|")[0]) for l in lines if l.split("|")[0].isdigit()]
        return max(ids) + 1 if ids else 1

def log_action(user_id: int, action: str, ip: str = "") -> None:
    lines = read_lines(LOGS_FILE)
    lid = _next_id(lines)
    timestamp = datetime.datetime.now().isoformat()
    rec = f"{lid}|{user_id}|{action}|{timestamp}|{ip}"
    append_line(LOGS_FILE, rec)

def login(email: str, password: str, ip: str = "") -> dict:
    auth = authenticate(email, password)
    if auth.get("success"):
        user_id = auth["user_id"]
        log_action(user_id, "LOGIN", ip)
        user = get_user_by_id(user_id)
        return {"success": True, "msg": "Login successful.", "user": user}
    else:
        # If we had email -> unknown user, can't log user id, but can optionally log failed attempt with user 0
        log_action(0, f"FAILED_LOGIN:{email}", ip)
        return {"success": False, "msg": auth.get("msg", "Auth failed.")}

def show_logs(limit: int = 100):
    lines = read_lines(LOGS_FILE)
    out = []
    for l in reversed(lines[-limit:]):
        lid, uid, action, ts, ip = l.split("|")
        out.append({"log_id": int(lid), "user_id": int(uid), "action": action, "timestamp": ts, "ip": ip})
    return out
