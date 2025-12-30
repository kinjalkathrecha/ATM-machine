from ATM import data as my_data
from ATM import crud as my_crud
from ATM import transaction as my_trans

def check_balance(card):
    print(f"Current balance: ₹{my_data.users[card]['balance']}")

def show_account_info(card):
    user = my_data.users[card]
    print("\n----- ACCOUNT INFORMATION -----")
    print("Name        :", user["name"])
    print("Bank        :", user["bank"])
    print("Balance     :", user["balance"])
    print("Withdrawn   :", user["daily_withdrawn"])
    print("Deposited   :", user["deposited_today"])
    print("Transactions:", user["transactions_today"])
    print("--------------------------------")

#user menu
def user_menu():
    while True:
        print("\n--- USER MENU ---")
        print("1. Add User")
        print("2. Update User")
        print("3. Delete User")
        print("4. Show All Users")
        print("5. Exit")
        choice = input("Choose option: ")
        if choice == "1": my_crud.add_user()
        elif choice == "2": my_crud.update_user()
        elif choice == "3": my_crud.delete_user()
        elif choice == "4": 
            for card, info in my_data.users.items():
                print(card, info)
        elif choice == "5": break
        else: print("Invalid choice")

def verify_tpin(card_num):
    if my_data.users[card_num]["tpin"] is None:
        print("T-PIN not created. Please create T-PIN first.")
        return False

    tpin = input("Enter transaction pin: ")
    if my_data.users[card_num]["tpin"] != tpin:
        print("Incorrect T-PIN")
        return False

    return True

#atm menu
# def atm_menu():
#     while True:
#         print("\n--- ATM MENU ---")
#         print("1. Add ATM")
#         print("2. Update ATM")
#         print("3. Delete ATM")
#         print("4. Show All ATMs")
#         print("5. insert Money into ATM")
#         print("6. Exit")
#         choice = input("Choose option: ")
#         if choice == "1": add_atm()
#         elif choice == "2": update_atm()
#         elif choice == "3": delete_atm()
#         elif choice == "4": show_all_atms()
#         elif choice == "5": insert_money_to_atm()
#         elif choice == "6": break
#         else: print("Invalid choice")

#bank menu
# def bank_menu():
#     while True:
#         print("\n--- BANK MENU ---")
#         print("1. Add Bank")
#         print("2. Update Bank")
#         print("3. Delete Bank")
#         print("4. Show All Banks")
#         print("5. Exit")
#         choice = input("Choose option: ")
#         if choice == "1": add_bank()
#         elif choice == "2": update_bank()
#         elif choice == "3": delete_bank()
#         elif choice == "4": show_all_banks()
#         elif choice == "5": break
#         else: print("Invalid choice")

def main_menu(card_num):
    while True:
        print("\n=== MAIN MENU ===")
        print("1. Check Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Account Info")
        print("5. Generate T-PIN")
        print("6. Update T-PIN")
        print("7. Exit")

        main_choice = input("Choose option: ")

        if main_choice == "1":
            check_balance(card_num)

        elif main_choice == "2":
            if verify_tpin(card_num):
                my_trans.withdraw_money(card_num)

        elif main_choice == "3":
            if verify_tpin(card_num):
                my_trans.deposit_money(card_num)

        elif main_choice == "4":
            show_account_info(card_num)

        elif main_choice == "5":
            my_crud.create_tpin(card_num)

        elif main_choice == "6":
            my_crud.update_tpin(card_num)

        elif main_choice == "7":
            break

        else:
            print("Invalid choice")

while True:
    print("\n1. enter card number")
    print("2. user menu")
    print("3. exit")
    # print("4. Custom")

    choice = input("enter choice: ")

    if choice == "1":
        card_num = input("enter card number: ")
        if card_num not in my_data.users:
            print("Invalid card number")
        else:
            main_menu(card_num)

    elif choice == "2":
        user_menu()

    elif choice == "3":
        print("Card removed. Thank you!")
        break

    # elif choice == "4":
    #     print("input card number")
    #     card_num = input("enter card number: ")
    #     my_data.users[card_num] = "Test card number"
    #     print("Received: ", my_data.users)

    else:
        print("Invalid choice")