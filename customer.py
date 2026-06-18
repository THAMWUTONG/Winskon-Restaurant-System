from utilities.feedbackHandler import (
    createFeedback
)
from utilities.userHandler import (
    userLogin, registerUser, changeUserDetails, deleteUser
)
from utilities.validation import (
    isEmptyInput, isValidContactNumber, isValidUsername, isValidProduct, isValidQuantity,
    isValidSize, isValidRating
)
from utilities.menuHandler import (
    displayMenu, findProduct
)
from utilities.ordersHandler import (
    cartManager, confirmOrder, checkOrder
)
from utilities.constants import (
    VALID_MEAL_SIZES
)

def customerMenu():
    """
    Displays the customer login interface and customer menu.

    The login interface prompts the customer to either login as a registered user,
    register a new user, or proceed as guest.
    The customer menu provide options for customer to manage their account, browse the menu,
    manage their cart, track their order, and review dishes.

    Both the login interface and the menu loops until the customer chooses to return to the previous menu.
    """
    while True:
        print("\nWould you like to proceed as guest or login to your account?")
        print("1. Proceed as guest")
        print("2. Login to my account")
        print("3. Register a new account")
        print("4. Return to main menu")
        guestOrLogin = input(">")

        if guestOrLogin == "2":
            loginUsername = input("Enter your username: ")
            loginPassword = input("Enter your password: ")
            userLoggedIn = userLogin(loginUsername, loginPassword)
            # Prompt existing user to enter login credentials and validate them.
            # This bool variable is used to identify if user is logged in.
            if not userLoggedIn:
                print("Invalid username or password. Please try again.")
        if guestOrLogin == "3":
            accountName = input("What is your name?\n")
            if isEmptyInput(accountName):
                print("This field is required. Please enter a value.")
                continue
            contactNumber = input("What is your contact number?\n")
            if not isValidContactNumber(contactNumber):
                print("Invalid contact number. Contact numbers must have no '-' characters and spaces, and not already taken.")
                continue
            newUsername = input("Create a username for your account: ")
            if not isValidUsername(newUsername):
                print("Invalid username. It must be alphanumeric and not already taken.")
                continue
            newPassword = input("Create a password for your account: ")
            if isEmptyInput(newPassword):
                print("This field is required. Please enter a value.")
                continue
            registerUser(newUsername, newPassword, accountName, contactNumber)
            continue
        if guestOrLogin == "1" or (guestOrLogin == "2" and userLoggedIn):
        # Check if the customer proceeded as guest or logged into their account.
            currentUser = loginUsername if guestOrLogin == "2" else "guest"
            # Set currentUser to username or 'guest' based on login method.
            # This is used for identifying the user in order placement.
            userCart = [f"{'My Cart':^69}" , "-" * 70, f"{'Item ID':<10} {'Item Name':<25} {'Item Size':<10} {'Quantity':<10} {'Price':<10}", "-" * 70]
            # Initialize userCart with table headers for displaying cart content.
            while True:
                print("\nWhat would you like to do?")
                print("1. Manage my account")
                print("2. Browse product catalogue")
                print("3. Manage my cart")
                print("4. Track my order")
                print("5. Review dishes")
                print("6. Return to previous menu")
                customerMenuSelection = input(">")

                if customerMenuSelection == "1" and guestOrLogin == "2":
                    # Check if customer is actually logged in before proceeding to account management.
                    while True:
                        print("\nWhat would you like to do?")
                        print("1. Update my account details")
                        print("2. Delete my account")
                        print("3. Return to previous menu")
                        AccMgmntSelection = input(">")

                        if AccMgmntSelection == "1":
                            # Any blank inputs in this if block are treated as signal to "not update the attribute".
                            newUsername = input("Enter your new username (Leave blank if you would like this unchanged): ")
                            if not isValidUsername(newUsername) and newUsername.strip() != "":
                                print("Invalid username. It must be alphanumeric and not already taken.")
                                continue
                            newPassword = input("Enter your new password (Leave blank if you would like this unchanged): ")
                            if newPassword.strip() != "":
                                confirmPassword = input("Re-enter your new password again for confirmation: ")
                                if confirmPassword != newPassword:
                                    print("Password does not match. Please try again.")
                                    continue
                            newAccountName = input("Enter your new account name (Leave blank if you would like this unchanged): ")
                            newContactNumber = input("Enter your new contact number (Leave blank if you would like this unchanged): ")
                            if not isValidContactNumber(newContactNumber) and newContactNumber.strip() != "":
                                print("Invalid contact number. Contact numbers must have no '-' characters and spaces, and not already taken.")
                                continue
                            changeUserDetails(loginUsername, newUsername, newContactNumber, newPassword, newAccountName)
                            break
                        elif AccMgmntSelection == "2":
                            confirmationPassword = input("Are you sure you want to delete your account? Please enter your password to confirm: ")
                            if confirmationPassword == loginPassword:
                                print("Account deleted successfully.")
                                deleteUser(loginUsername)
                                break
                            else:
                                print("Invalid password! Account deletion cancelled.")
                                continue
                        elif AccMgmntSelection == "3":
                            break
                elif customerMenuSelection == "2":
                    while True:
                        print("Which menu would you like to see?")
                        print("1. Main dishes")
                        print("2. Side dishes")
                        print("3. Desserts")
                        print("4. Beverage")
                        print("5. Return to previous menu")
                        displayMenuChoice = input(">")

                        if displayMenuChoice in ("1", "2", "3", "4"):
                            displayMenu(displayMenuChoice)
                        elif displayMenuChoice == "5":
                            break
                        else:
                            print("Invalid input! Please try again.")
                elif customerMenuSelection == "3":
                    while True:
                        print("\n".join(userCart))
                        print("\n\n\nWhat would you like to do?")
                        print("1. Add item to my cart")
                        print("2. Remove item from my cart")
                        print("3. Confirm my order")
                        print("4. Return to previous menu")
                        userChoice = input(">")

                        # .zfill(3) is used to standardize all item IDs to 3 digits (e.g. "5" -> "005")
                        # This ensures the input is compatible with internal product searching logic.
                        if userChoice == "1":
                            itemToAdd = input("Enter the Item ID of the item that you would like to add: ")
                            if not isValidProduct(itemToAdd.zfill(3)):
                                print("Product not found! Please try again.")
                                continue
                            quantity = input("Enter the quantity: ")
                            if not isValidQuantity(quantity):
                                print("Invalid quantity. Quantity must be a decimal or a whole number, and must not be less than 0.")
                                continue
                            cartManager(userCart, itemToAdd.zfill(3), quantity)
                        elif userChoice == "2":
                            itemToRemove = input("Enter the Item ID of the item that you would like to remove: ")
                            cartManager(userCart, itemToRemove=itemToRemove.zfill(3))
                        elif userChoice == "3":
                            # Ensure that the userCart has contents by skipping the first 4 elements (table headers).
                            if len(userCart) > 4:
                                tableNumber = input("Please enter your table number: ")
                                if not isValidQuantity(tableNumber):
                                    print("Invalid table number. Please try again.")
                                    continue
                                confirmOrder(userCart, currentUser, tableNumber.zfill(3))
                                break
                            elif len(userCart) <= 4:
                                print("Please add something to your cart before placing an order.")
                        elif userChoice == "4":
                            break
                elif customerMenuSelection == "4":
                    trackOrderID = input("Enter your order ID: ")
                    checkOrder(trackOrderID)
                elif customerMenuSelection == "5":
                    foodToReview = input("Enter the food that you want to review: ")
                    if not findProduct(foodToReview):
                        print("Food item does not exist on the menu. Please try again.")
                        continue
                    sizeOfFood = input("Enter the size of the food: ")
                    if not isValidSize(sizeOfFood):
                        print(f"Invalid input! Valid food sizes are {', '.join(VALID_MEAL_SIZES)}")
                        continue
                    rating = input("Rate the food on a scale of 1 to 5: ")
                    if not isValidRating(rating):
                        print("Invalid input! Rating must be decimals from 1 to 5.")
                        continue
                    review = input("Write your reviews: ")
                    createFeedback(foodToReview, sizeOfFood, rating, review)
                elif customerMenuSelection == "6":
                    break
                else:
                    print("Invalid input! Please try again.")
        elif guestOrLogin == "4":
            break
        else:
            print("Invalid input! Please try again.")