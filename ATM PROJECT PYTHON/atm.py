def read_data():
    try:
        with open("data.txt", "r") as file:
            pin = file.readline().strip()
            balance = float(file.readline().strip())
            return pin, balance
    except:
        return "1234", 0.0


def write_data(pin, balance):
    with open("data.txt", "w") as file:
        file.write(pin + "\n")
        file.write(str(balance))


def verify_pin(saved_pin):
    attempts = 3
    while attempts > 0:
        entered_pin = input("Enter your PIN: ")
        if entered_pin == saved_pin:
            return True
        else:
            attempts -= 1
            print(f"Wrong PIN! Attempts left: {attempts}")
    return False


def change_pin(old_pin, balance):
    current_pin = input("Enter current PIN: ")
    if current_pin == old_pin:
        new_pin = input("Enter new PIN: ")
        write_data(new_pin, balance)
        print("PIN changed successfully!")
        return new_pin
    else:
        print("Incorrect current PIN!")
        return old_pin


def atm_menu():
    print("\n==== ATM MENU ====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Change PIN")
    print("5. Exit")


pin, balance = read_data()

print("Welcome to ATM Simulation System")

if not verify_pin(pin):
    print("Card blocked due to multiple wrong attempts!")
    exit()

while True:
    atm_menu()
    choice = input("Choose option: ")

    if choice == "1":
        print(f"Your Balance is: Rs {balance}")

    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            write_data(pin, balance)
            print("Amount deposited successfully!")
        else:
            print("Invalid amount!")

    elif choice == "3":
        amount = float(input("Enter withdraw amount: "))
        if amount > balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Invalid amount!")
        else:
            balance -= amount
            write_data(pin, balance)
            print("Please collect your cash.")

    elif choice == "4":
        pin = change_pin(pin, balance)

    elif choice == "5":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid option, try again.")
