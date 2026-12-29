# First solo/public project, case-use for learning/portfolio

# Personal Financial Planner
# Program to help users manage their personal finances by tracking income, expenses, and savings goals.

accounts = {"checking": 0, "savings": 0, "investments": 0}

def menu():                                                                  # Main menu loop
    print("Welcome to the personal financial calculator! ")
    while True:
        print("Enter an option from the menu to proceed")
        print("1. View balance")
        print("2. Exit")
        print("3. Update Accounts")
        try:
            choice = int(input("Enter choice: "))
            if choice == 1:
                view_balance()
            elif choice == 2:
                print("Goodbye")
                break
            elif choice == 3:
                update_account()
            else:
                print("no other option(s) available right now")
        except ValueError:
            print("Please enter valid number")


def view_balance():                         # View all balances
    print(accounts)

def update_account():                        # adding/subtract from account balance
    print("Select account to update")
    print("1. checking")
    print("2. savings")
    print("3. investments")
    choice = input("Enter choice: ")
    if choice == "1":
        account = "checking"
    elif choice == "2":
        account = "savings"
    else:
        account = "investments"
    try:
        amount = float(input("Enter amount(enter - to subtract): "))
        accounts[account] += amount
        print(f"Updated {account}, New Balance: ${accounts[account]}")
    except ValueError:
        print("Please enter a valid number")

# def add_expense():
#     name = input("Name the expense: ")

#     try:
#         amount = float(input("Enter amount: "))
#     except ValueError:
#         print("Please enter valid amount")


menu()



