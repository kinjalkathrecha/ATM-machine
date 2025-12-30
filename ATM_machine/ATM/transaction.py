from ATM import data as my_data
from ATM import var as my_var
from ATM import crud as my_crud
def withdraw_money(card):
    atm_id = my_crud.choose_atm()
    if not atm_id:
        return
    user = my_data.users[card]
    atm = my_data.atms[atm_id]
    try:
        amount = int(input(f"Enter amount to withdraw : "))
    except ValueError:
        print("Invalid input")
        return

    if amount > my_var.MAX_WITHDRAW_PER_TRANS:
        print("reached per transaction limit")
        return
    if user["daily_withdrawn"] + amount > my_var.MAX_DAILY_WITHDRAW:
        print("Daily withdrawal limit reached")
        return
    if user["transactions_today"] >= my_var.MAX_TRANS_PER_DAY:
        print("Daily transaction limit reached")
        return
    if atm["balance"] < amount:
        print("ATM has insufficient cash")
        return

    total_amount = amount
    if user["bank"] != atm["bank"]:
        total_amount += amount * my_var.OTHER_BANK_CHARGE

    if user["balance"] < total_amount:
        print("Insufficient balance")
        return

    user["balance"] -= total_amount
    atm["balance"] -= amount
    user["daily_withdrawn"] += amount
    user["transactions_today"] += 1

    print(f"Withdrawn ₹{amount} from {atm['bank']} ATM")
    if user["bank"] != atm["bank"]:
        print(f"Other bank charge applied: ₹{total_amount - amount}")

def deposit_money(card):
    atm_id = my_crud.choose_atm()
    if not atm_id:
        return
    user = my_data.users[card]
    atm = my_data.atms[atm_id]
    try:
        amount = int(input(f"Enter amount to deposit: "))
    except ValueError:
        print("Invalid input")
        return

    if amount <= 0 or amount > my_var.MAX_DEPOSIT_PER_TRANS:
        print("Deposit reached per transaction limit")
        return
    if user["deposited_today"] + amount > my_var.MAX_DEPOSIT_PER_DAY:
        print("Daily deposit limit reached")
        return
    if user["transactions_today"] >= my_var.MAX_TRANS_PER_DAY:
        print("Daily transaction limit reached")
        return

    user["balance"] += amount
    user["deposited_today"] += amount
    user["transactions_today"] += 1
    atm["balance"] += amount

    print(f"Deposited ₹{amount} via {atm['bank']} ATM")
