import json
import random
import string
from pathlib import Path
from datetime import datetime


class Bank:

    DATABASE = "data.json"

    def __init__(self):
        self.data = self.load_data()

    # ==============================
    # Database
    # ==============================

    def load_data(self):
        if Path(self.DATABASE).exists():
            try:
                with open(self.DATABASE, "r") as file:
                    return json.load(file)
            except json.JSONDecodeError:
                return []
        return []

    def save_data(self):
        with open(self.DATABASE, "w") as file:
            json.dump(self.data, file, indent=4)

    # ==============================
    # Account Number Generator
    # ==============================

    def generate_account(self):

        while True:

            account = (
                "".join(random.choices(string.ascii_uppercase, k=3))
                + "".join(random.choices(string.digits, k=7))
            )

            exists = False

            for user in self.data:
                if user["account_no"] == account:
                    exists = True
                    break

            if not exists:
                return account

    # ==============================
    # Authentication
    # ==============================

    def authenticate(self, account_no, pin):

        try:
            pin = int(pin)
        except:
            return None

        for user in self.data:

            if (
                user["account_no"] == account_no
                and user["pin"] == pin
            ):
                return user

        return None

    # ==============================
    # Create Account
    # ==============================

    def create_account(self, name, age, email, pin):

        if age < 18:
            return False, "Age must be at least 18."

        if not str(pin).isdigit():
            return False, "PIN must be numeric."

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        for user in self.data:

            if user["email"].lower() == email.lower():
                return False, "Email already registered."

        account = {

            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "account_no": self.generate_account(),
            "balance": 0,

            "transactions": []

        }

        self.data.append(account)

        self.save_data()

        return True, account["account_no"]

    # ==============================
    # Deposit
    # ==============================

    def deposit(self, account_no, pin, amount):

        user = self.authenticate(account_no, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        try:
            amount = float(amount)
        except:
            return False, "Invalid Amount."

        if amount <= 0:
            return False, "Amount must be greater than zero."

        user["balance"] += amount

        user["transactions"].append({

            "type": "Deposit",

            "amount": amount,

            "time": datetime.now().strftime("%d-%m-%Y %H:%M"),

            "balance": user["balance"]

        })

        self.save_data()

        return True, f"₹{amount} deposited successfully."

    # ==============================
    # Withdraw
    # ==============================

    def withdraw(self, account_no, pin, amount):

        user = self.authenticate(account_no, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        try:
            amount = float(amount)
        except:
            return False, "Invalid Amount."

        if amount <= 0:
            return False, "Amount must be greater than zero."

        if amount > user["balance"]:
            return False, "Insufficient Balance."

        user["balance"] -= amount

        user["transactions"].append({

            "type": "Withdraw",

            "amount": amount,

            "time": datetime.now().strftime("%d-%m-%Y %H:%M"),

            "balance": user["balance"]

        })

        self.save_data()

        return True, f"₹{amount} withdrawn successfully."

    # ==============================
    # Balance Enquiry
    # ==============================

    def get_balance(self, account_no, pin):

        user = self.authenticate(account_no, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        return True, user["balance"]

    # ==============================
    # Account Details
    # ==============================

    def get_details(self, account_no, pin):

        user = self.authenticate(account_no, pin)

        if user is None:
            return None

        return {

            "name": user["name"],

            "age": user["age"],

            "email": user["email"],

            "account_no": user["account_no"],

            "balance": user["balance"]

        }
    # ==============================
    # Update Details
    # ==============================

    def update_details(self, account_no, pin, name=None, email=None):

        user = self.authenticate(account_no, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        # Check duplicate email
        if email:
            for account in self.data:
                if (
                    account["email"].lower() == email.lower()
                    and account["account_no"] != account_no
                ):
                    return False, "Email already exists."

            user["email"] = email

        if name:
            user["name"] = name

        self.save_data()

        return True, "Details updated successfully."

    # ==============================
    # Change PIN
    # ==============================

    def change_pin(self, account_no, old_pin, new_pin):

        user = self.authenticate(account_no, old_pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if not str(new_pin).isdigit():
            return False, "PIN must be numeric."

        if len(str(new_pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        user["pin"] = int(new_pin)

        self.save_data()

        return True, "PIN changed successfully."

    # ==============================
    # Transfer Money
    # ==============================

    def transfer(self, sender_acc, pin, receiver_acc, amount):

        sender = self.authenticate(sender_acc, pin)

        if sender is None:
            return False, "Invalid Sender Account."

        receiver = None

        for account in self.data:
            if account["account_no"] == receiver_acc:
                receiver = account
                break

        if receiver is None:
            return False, "Receiver account not found."

        if sender_acc == receiver_acc:
            return False, "Cannot transfer to the same account."

        try:
            amount = float(amount)
        except:
            return False, "Invalid Amount."

        if amount <= 0:
            return False, "Amount must be greater than zero."

        if amount > sender["balance"]:
            return False, "Insufficient Balance."

        sender["balance"] -= amount
        receiver["balance"] += amount

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M")

        sender["transactions"].append({
            "type": "Transfer Sent",
            "to": receiver_acc,
            "amount": amount,
            "time": current_time,
            "balance": sender["balance"]
        })

        receiver["transactions"].append({
            "type": "Transfer Received",
            "from": sender_acc,
            "amount": amount,
            "time": current_time,
            "balance": receiver["balance"]
        })

        self.save_data()

        return True, "Money transferred successfully."

    # ==============================
    # Transaction History
    # ==============================

    def get_transactions(self, account_no, pin):

        user = self.authenticate(account_no, pin)

        if user is None:
            return None

        return user["transactions"]

    # ==============================
    # Delete Account
    # ==============================

    def delete_account(self, account_no, pin):

        user = self.authenticate(account_no, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        self.data.remove(user)

        self.save_data()

        return True, "Account deleted successfully."

    # ==============================
    # Admin - Get All Accounts
    # ==============================

    def get_all_accounts(self):

        accounts = []

        for user in self.data:

            accounts.append({

                "name": user["name"],
                "email": user["email"],
                "account_no": user["account_no"],
                "balance": user["balance"]

            })

        return accounts

    # ==============================
    # Search Account
    # ==============================

    def search_account(self, account_no):

        for user in self.data:

            if user["account_no"] == account_no:
                return user

        return None