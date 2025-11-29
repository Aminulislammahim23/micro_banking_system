# api/account_api.py
from typing import List, Optional, Dict
from .file_manager import read_lines, write_lines, append_line
from .user_api import get_user_by_id

ACCOUNTS_FILE = "accounts.txt"
# account format: account_id|user_id|account_number|account_type|balance|status

def _next_id(lines: List[str]) -> int:
    if not lines:
        return 1
    last = lines[-1].split("|")[0]
    try:
        return int(last) + 1
    except:
        ids = [int(l.split("|")[0]) for l in lines if l.split("|")[0].isdigit()]
        return max(ids) + 1 if ids else 1

def _generate_account_number(user_id: int, account_id: int) -> str:
    return f"AC{user_id:04d}{account_id:06d}"

def create_account(user_id: int, account_type: str = "Savings", initial_deposit: float = 0.0) -> Dict:
    # check user exists
    user = get_user_by_id(user_id)
    if not user:
        return {"success": False, "msg": "User not found."}
    lines = read_lines(ACCOUNTS_FILE)
    acc_id = _next_id(lines)
    acc_no = _generate_account_number(user_id, acc_id)
    balance = float(initial_deposit)
    record = f"{acc_id}|{user_id}|{acc_no}|{account_type}|{balance:.2f}|ACTIVE"
    append_line(ACCOUNTS_FILE, record)
    return {"success": True, "msg": "Account created.", "account_id": acc_id, "account_number": acc_no}

def list_accounts() -> List[Dict]:
    lines = read_lines(ACCOUNTS_FILE)
    res = []
    for l in lines:
        aid, uid, acc_no, atype, bal, status = l.split("|")
        res.append({"account_id": int(aid), "user_id": int(uid), "account_number": acc_no, "account_type": atype, "balance": float(bal), "status": status})
    return res

def get_account_by_id(account_id: int) -> Optional[Dict]:
    lines = read_lines(ACCOUNTS_FILE)
    for l in lines:
        aid, uid, acc_no, atype, bal, status = l.split("|")
        if int(aid) == account_id:
            return {"account_id": int(aid), "user_id": int(uid), "account_number": acc_no, "account_type": atype, "balance": float(bal), "status": status}
    return None

def get_accounts_by_user(user_id: int) -> List[Dict]:
    lines = read_lines(ACCOUNTS_FILE)
    out = []
    for l in lines:
        aid, uid, acc_no, atype, bal, status = l.split("|")
        if int(uid) == user_id:
            out.append({"account_id": int(aid), "account_number": acc_no, "balance": float(bal), "status": status, "account_type": atype})
    return out

def update_account(account_id: int, account_type: Optional[str]=None, status: Optional[str]=None) -> Dict:
    lines = read_lines(ACCOUNTS_FILE)
    new_lines = []
    updated = False
    for l in lines:
        aid, uid, acc_no, atype, bal, stat = l.split("|")
        if int(aid) == account_id:
            atype = account_type or atype
            stat = status or stat
            new_lines.append(f"{aid}|{uid}|{acc_no}|{atype}|{bal}|{stat}")
            updated = True
        else:
            new_lines.append(l)
    if not updated:
        return {"success": False, "msg": "Account not found."}
    write_lines(ACCOUNTS_FILE, new_lines)
    return {"success": True, "msg": "Account updated."}

def delete_account(account_id: int) -> Dict:
    lines = read_lines(ACCOUNTS_FILE)
    new_lines = [l for l in lines if int(l.split("|")[0]) != account_id]
    if len(new_lines) == len(lines):
        return {"success": False, "msg": "Account not found."}
    write_lines(ACCOUNTS_FILE, new_lines)
    return {"success": True, "msg": "Account deleted."}

def _update_balance(account_id: int, new_balance: float) -> None:
    lines = read_lines(ACCOUNTS_FILE)
    new_lines = []
    for l in lines:
        aid, uid, acc_no, atype, bal, stat = l.split("|")
        if int(aid) == account_id:
            new_lines.append(f"{aid}|{uid}|{acc_no}|{atype}|{new_balance:.2f}|{stat}")
        else:
            new_lines.append(l)
    write_lines(ACCOUNTS_FILE, new_lines)
