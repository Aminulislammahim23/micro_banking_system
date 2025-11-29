import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from api import user_api, account_api, transaction_api, security_api


def pause():
    input("\nPress Enter to continue...")

def user_management_menu():
    while True:
        print("\n--- User Management ---")
        print("1. Add User")
        print("2. Update User")
        print("3. Delete User")
        print("4. Show All Users")
        print("0. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            phone = input("Phone: ").strip()
            password = input("Password: ").strip()
            res = user_api.add_user(name, email, phone, password)
            print(res["msg"])
            pause()
        elif choice == "2":
            try:
                uid = int(input("User ID to update: ").strip())
            except:
                print("Invalid ID")
                continue
            name = input("New name (leave blank to keep): ").strip() or None
            email = input("New email (leave blank to keep): ").strip() or None
            phone = input("New phone (leave blank to keep): ").strip() or None
            res = user_api.update_user(uid, name, email, phone)
            print(res["msg"])
            pause()
        elif choice == "3":
            try:
                uid = int(input("User ID to delete: ").strip())
            except:
                print("Invalid ID")
                continue
            res = user_api.delete_user(uid)
            print(res["msg"])
            pause()
        elif choice == "4":
            users = user_api.list_users()
            print("\nUsers:")
            for u in users:
                print(f"{u['user_id']}. {u['name']} | {u['email']} | {u['phone']}")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def account_management_menu():
    while True:
        print("\n--- Account Management ---")
        print("1. Create Account")
        print("2. Update Account")
        print("3. Delete Account")
        print("4. Show All Accounts")
        print("5. Show Accounts by User ID")
        print("0. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                uid = int(input("User ID: ").strip())
            except:
                print("Invalid user ID")
                continue
            atype = input("Account Type (Savings/Current): ").strip() or "Savings"
            deposit = float(input("Initial deposit (0 if none): ").strip() or 0)
            res = account_api.create_account(uid, atype, deposit)
            print(res["msg"])
            pause()
        elif choice == "2":
            try:
                aid = int(input("Account ID to update: ").strip())
            except:
                print("Invalid account ID")
                continue
            atype = input("New Account Type (leave blank to keep): ").strip() or None
            status = input("Status (ACTIVE/INACTIVE) (leave blank to keep): ").strip() or None
            res = account_api.update_account(aid, atype, status)
            print(res["msg"])
            pause()
        elif choice == "3":
            try:
                aid = int(input("Account ID to delete: ").strip())
            except:
                print("Invalid account ID")
                continue
            res = account_api.delete_account(aid)
            print(res["msg"])
            pause()
        elif choice == "4":
            accounts = account_api.list_accounts()
            print("\nAccounts:")
            for a in accounts:
                print(f"{a['account_id']}. {a['account_number']} | User:{a['user_id']} | {a['account_type']} | Balance: {a['balance']:.2f} | {a['status']}")
            pause()
        elif choice == "5":
            try:
                uid = int(input("User ID: ").strip())
            except:
                print("Invalid user ID")
                continue
            accs = account_api.get_accounts_by_user(uid)
            if not accs:
                print("No accounts")
            else:
                for a in accs:
                    print(f"{a['account_id']}. {a['account_number']} | {a['account_type']} | Balance: {a['balance']:.2f} | {a['status']}")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def transaction_menu():
    while True:
        print("\n--- Transactions ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. Transaction History")
        print("0. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                aid = int(input("Account ID: ").strip())
                amt = float(input("Amount: ").strip())
            except:
                print("Invalid input")
                continue
            res = transaction_api.deposit(aid, amt)
            print(res["msg"])
            pause()
        elif choice == "2":
            try:
                aid = int(input("Account ID: ").strip())
                amt = float(input("Amount: ").strip())
            except:
                print("Invalid input")
                continue
            res = transaction_api.withdraw(aid, amt)
            print(res["msg"])
            pause()
        elif choice == "3":
            try:
                from_a = int(input("From Account ID: ").strip())
                to_a = int(input("To Account ID: ").strip())
                amt = float(input("Amount: ").strip())
            except:
                print("Invalid input")
                continue
            res = transaction_api.transfer(from_a, to_a, amt)
            print(res["msg"])
            pause()
        elif choice == "4":
            try:
                aid = int(input("Account ID: ").strip())
            except:
                print("Invalid account ID")
                continue
            hist = transaction_api.transaction_history(aid, limit=50)
            if not hist:
                print("No transactions")
            else:
                for t in hist:
                    print(f"{t['trx_id']}. {t['date']} | {t['type']} | {t['amount']:.2f} | BalAfter: {t['balance_after']:.2f} | {t['reference']}")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def security_menu():
    while True:
        print("\n--- Security ---")
        print("1. Login")
        print("2. Change Password")
        print("3. Show Logs")
        print("0. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            email = input("Email: ").strip()
            pw = input("Password: ").strip()
            res = security_api.login(email, pw)
            print(res["msg"])
            pause()
        elif choice == "2":
            try:
                uid = int(input("User ID: ").strip())
            except:
                print("Invalid user ID")
                continue
            old = input("Old password: ").strip()
            new = input("New password: ").strip()
            res = user_api.change_password(uid, old, new)
            print(res["msg"])
            pause()
        elif choice == "3":
            logs = security_api.show_logs(50)
            for l in logs:
                print(f"{l['log_id']}. User:{l['user_id']} | {l['action']} | {l['timestamp']} | IP:{l['ip']}")
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

def main_menu():
    print("====== Micro Banking System (Console) ======")
    while True:
        print("\nMain Menu")
        print("1. User Management")
        print("2. Account Management")
        print("3. Transactions")
        print("4. Security")
        print("0. Exit")
        c = input("Choose: ").strip()
        if c == "1":
            user_management_menu()
        elif c == "2":
            account_management_menu()
        elif c == "3":
            transaction_menu()
        elif c == "4":
            security_menu()
        elif c == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()
