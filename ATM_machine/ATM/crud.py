import random
from ATM import data as my_data

def generate_card_number():
    while True:
        card = str(random.randint(100000000000, 999999999999))
        if card not in my_data.users:
            return card

def generate_pin():
    return str(random.randint(100, 999))

def show_atm_options():
    print("\nAvailable ATMs:")
    for atm_id, atm in my_data.atms.items():
        print(f"{atm_id} → {atm['bank']} ")

def choose_atm():
    show_atm_options()
    atm_id = input("Choose ATM ID: ")
    if atm_id not in my_data.atms:
        print("Invalid ATM selection")
        return None
    return atm_id

def create_tpin(card_num):
    if my_data.users[card_num]["tpin"] is not None:
        print("T-PIN already exists. Use update T-PIN option.")
        return

    while True:
        tpin = input("Create 4-digit T-PIN: ")
        if tpin.isdigit() and len(tpin) == 4:
            my_data.users[card_num]["tpin"] = tpin
            print("T-PIN created successfully")
            break
        else:
            print("Invalid T-PIN. Must be exactly 4 digits.")

def update_tpin(card_num):
    if my_data.users[card_num]["tpin"] is None:
        print("No T-PIN found. Please create one first.")
        return

    old_tpin = input("Enter current T-PIN: ")
    if my_data.users[card_num]["tpin"] != old_tpin:
        print("Incorrect current T-PIN")
        return

    while True:
        new_tpin = input("Enter new 4-digit T-PIN: ")
        if new_tpin.isdigit() and len(new_tpin) == 4:
            my_data.users[card_num]["tpin"] = new_tpin
            print("T-PIN updated successfully")
            break
        else:
            print("Invalid T-PIN. Must be exactly 4 digits.")

#user crud
def add_user():
    name = input("Enter user name: ")
    bank = input("Enter bank code for user:(like-'SBI') ")
    if bank not in my_data.banks:
        print("Bank does not exist! Add it first.")
        return
    card_number = generate_card_number()
    pin = generate_pin()
    my_data.users[card_number] = {
        "name": name,
        "bank": bank,
        "balance": 0,
        "daily_withdrawn": 0,
        "deposited_today": 0,
        "transactions_today": 0,
        "pin": pin,
        "tpin":None
    }
    print(f"User added! Card: {card_number}, PIN: {pin}")
    print("added user:",my_data.users)

def update_user():
    card = input("Enter card number to update: ")
    if card not in my_data.users:
        print("User not found")
        return
    user = my_data.users[card]
    user["name"] = input(f"Enter new name (current: {user['name']}): ") or user["name"]
    user["bank"] = input(f"Enter new bank (current: {user['bank']}): ") or user["bank"]
    print("User updated successfully")

def delete_user():
    card = input("Enter card number to delete: ")
    if card not in my_data.users:
        print("User not found")
        return
    del my_data.users[card]
    print(f"User {card} deleted successfully")

#atm crud
# def add_atm():
#     atm_id = input("Enter new ATM ID: ")
#     if atm_id in atms:
#         print("ATM already exists!")
#         return
#     bank = input("Enter bank code for ATM: ")
#     if bank not in banks:
#         print("Bank does not exist! Add it first.")
#         return
#     try:
#         balance = int(input("Enter initial balance for ATM: "))
#     except ValueError:
#         print("Invalid input")
#         return
#     atms[atm_id] = {"bank": bank, "balance": balance}
#     print(f"ATM {atm_id} for {bank} added with balance ₹{balance}")

# def update_atm():
#     atm_id = input("Enter ATM ID to update: ")
#     if atm_id not in atms:
#         print("ATM not found")
#         return
#     atm = atms[atm_id]
#     new_bank = input(f"Enter new bank (current: {atm['bank']}): ") or atm['bank']
#     atm['bank'] = new_bank
#     print(f"ATM {atm_id} updated successfully")

# def delete_atm():
#     atm_id = input("Enter ATM ID to delete: ")
#     if atm_id not in atms:
#         print("ATM not found")
#         return
#     del atms[atm_id]
#     print(f"ATM {atm_id} deleted successfully")

# def insert_money_to_atm():
#     atm_id = choose_atm()
#     if not atm_id:
#         return
#     try:
#         amount = int(input("Enter amount to load into ATM: "))
#     except ValueError:
#         print("Invalid input")
#         return
#     atms[atm_id]["balance"] += amount
#     print(f"ATM {atm_id} loaded with ₹{amount}")

# def show_all_atms():
#     print("\n--- ALL ATMs ---")
#     for atm_id, info in atms.items():
#         print(f"{atm_id}: Bank={info['bank']}, Balance={info['balance']}")

# #bank crud
# def add_bank():
#     bank_code = input("Enter bank code (e.g., SBI): ")
#     if bank_code in banks:
#         print("Bank already exists!")
#         return
#     bank_name = input("Enter bank full name: ")
#     banks[bank_code] = bank_name
#     print(f"Bank {bank_code} ({bank_name}) added successfully")

# def update_bank():
#     bank_code = input("Enter bank code to update: ")
#     if bank_code not in banks:
#         print("Bank not found")
#         return
#     bank_name = input(f"Enter new full name (current: {banks[bank_code]}): ") or banks[bank_code]
#     banks[bank_code] = bank_name
#     print(f"Bank {bank_code} updated successfully")

# def delete_bank():
#     bank_code = input("Enter bank code to delete: ")
#     if bank_code not in banks:
#         print("Bank not found")
#         return
#     linked_users = [u for u in users.values() if u["bank"] == bank_code]
#     linked_atms = [a for a in atms.values() if a["bank"] == bank_code]
#     if linked_users or linked_atms:
#         print("Cannot delete bank! Users or ATMs are linked.")
#         return
#     del banks[bank_code]
#     print(f"Bank {bank_code} deleted successfully")

# def show_all_banks():
#     print("\n--- ALL BANKS ---")
#     for code, name in banks.items():
#         print(f"{code} → {name}")

