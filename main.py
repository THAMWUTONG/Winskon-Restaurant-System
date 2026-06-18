import manager
import customer
import Cashier.welcomepage_menu
import Chef.chef_main
import Cleaner.cleaner_main

def main():
    """Display the main menu of the program."""
    while True:
        print("Welcome to Winskon's Restaurant System.")
        print("Please select an option to continue.")
        print("1. Manager\n2. Customer\n3. Cashier\n4. Chef\n5. Cleaner\n6. End the session")

        menuSelection = input(">")

        if menuSelection == "1":
            if manager.managerLogin():
                manager.managerMenu()
        elif menuSelection == "2":
            customer.customerMenu()
        elif menuSelection == "3":
            Cashier.welcomepage_menu.entry()
        elif menuSelection == "4":
            Chef.chef_main.chef_entry()
        elif menuSelection == "5":
            Cleaner.cleaner_main.cleaner_entry()
        elif menuSelection == "6":
            print("Session ended.")
            exit()
        else:
            print("Invalid input! Please try again.\n")
            
if __name__ == "__main__":
    main()
    # Runs the main() function only if this file is opened and not imported as a module.
