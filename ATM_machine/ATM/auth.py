from ATM import data as my_data
def authenticate_user():
    card = input("Enter card number: ")
    tpin = input("Enter PIN: ")
    if card in my_data.users and my_data.users[card]["tpin"] == tpin:
        print("\nAuthentication successful")
        return card
    else:
        print("\nInvalid card number or PIN")
        return None