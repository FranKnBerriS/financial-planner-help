# First solo/public project, case-use for learning/portfolio

# Personal Financial Planner
# Program to help users manage their personal finances by tracking income, expenses, and savings goals.

accounts = {"checking": 0, "savings": 0, "investments": 0}

def menu():
    print("Welcome to the personal financial calculator! ")
    while True:
        print("Enter an option from the menu to proceed")
        print("1. View balance")
        print("2. Exit")
        try:
            choice = int(input("Enter choice: "))
            if choice == 1:
                view_balance()
            elif choice == 2:
                print("Goodbye")
                break
            else:
                print("no other option(s) available right now")
        except ValueError:
            print("Please enter valid number")


def view_balance():
    print(accounts)


menu()



