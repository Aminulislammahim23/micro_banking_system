# api/transaction_api.py
from typing import Dict, List, Optional
from .file_manager import read_lines, append_line
from .account_api import get_account_by_id, _update_balance
import datetime

TRANSACTIONS_FILE = "transactions.txt"
# trx format: trx_id|account_id|type|amount|reference|date|balance_after

def _next_id(lines: List[str]) -> int:
    if not lines:
        return 1
    last = lines[-1].split("|")[0]
    try:
        return int(last) + 1
    except:
        ids = [int(l.split("|")[0]) for l in lines if l.split("|")[0].isdigit()]
        return max(ids) + 1 if ids else 1

def _record_transaction(account_id: int, ttype: str, amount: float, reference: str, balance_after: float) -> None:
    lines = read_lines(TRANSACTIONS_FILE)
    trx_id = _next_id(lines)
    date = datetime.datetime.now().isoformat()
    rec = f"{trx_id}|{account_id}|{ttype}|{amount:.2f}|{reference}|{date}|{balance_after:.2f}"
    append_line(TRANSACTIONS_FILE, rec)

def deposit(account_id: int, amount: float) -> Dict:
    if amount <= 0:
        return {"success": False, "msg": "Deposit amount must be positive."}
    acc = get_account_by_id(account_id)
    if not acc:
        return {"success": False, "msg": "Account not found."}
    new_balance = acc["balance"] + amount
    _update_balance(account_id, new_balance)
    _record_transaction(account_id, "DEPOSIT", amount, "Deposit", new_balance)
    return {"success": True, "msg": f"Deposited {amount:.2f}. New balance {new_balance:.2f}"}

def withdraw(account_id: int, amount: float) -> Dict:
    if amount <= 0:
        return {"success": False, "msg": "Withdraw amount must be positive."}
    acc = get_account_by_id(account_id)
    if not acc:
        return {"success": False, "msg": "Account not found."}
    if acc["balance"] < amount:
        return {"success": False, "msg": "Insufficient balance."}
    new_balance = acc["balance"] - amount
    _update_balance(account_id, new_balance)
    _record_transaction(account_id, "WITHDRAW", amount, "Withdraw", new_balance)
    return {"success": True, "msg": f"Withdrawn {amount:.2f}. New balance {new_balance:.2f}"}

def transfer(from_account_id: int, to_account_id: int, amount: float) -> Dict:
    if amount <= 0:
        return {"success": False, "msg": "Amount must be positive."}
    acc_from = get_account_by_id(from_account_id)
    acc_to = get_account_by_id(to_account_id)
    if not acc_from or not acc_to:
        return {"success": False, "msg": "One or both accounts not found."}
    if acc_from["balance"] < amount:
        return {"success": False, "msg": "Insufficient balance in source account."}
    new_bal_from = acc_from["balance"] - amount
    new_bal_to = acc_to["balance"] + amount
    _update_balance(from_account_id, new_bal_from)
    _update_balance(to_account_id, new_bal_to)
    _record_transaction(from_account_id, "TRANSFER_DEBIT", amount, f"To:{acc_to['account_number']}", new_bal_from)
    _record_transaction(to_account_id, "TRANSFER_CREDIT", amount, f"From:{acc_from['account_number']}", new_bal_to)
    return {"success": True, "msg": f"Transferred {amount:.2f} from {acc_from['account_number']} to {acc_to['account_number']}"}

def transaction_history(account_id: int, limit: Optional[int]=100) -> List[Dict]:
    lines = read_lines(TRANSACTIONS_FILE)
    out = []
    for l in reversed(lines):
        parts = l.split("|")
        trxid, aid, ttype, amt, ref, date, bal_after = parts
        if int(aid) == account_id:
            out.append({
                "trx_id": int(trxid),
                "account_id": int(aid),
                "type": ttype,
                "amount": float(amt),
                "reference": ref,
                "date": date,
                "balance_after": float(bal_after)
            })
            if len(out) >= limit:
                break
    return out
