from utilities.userHandler import (
    deleteUser, showUser, changeUserDetails
)
from utilities.ordersHandler import (
    checkOrder, updateOrderStatus
)
from utilities.financeHandler import (
    revenueCalc, expensesCalc, createExpenses, updateExpenses, deleteExpenses, profitabilityCheck
)
from utilities.inventoryHandler import (
    retrieveUnit, createIngredient, updateIngredient,
    deleteIngredient, purchaseIngredient
)
from utilities.feedbackHandler import (
    viewFeedback
)
from utilities.menuHandler import (
    createProduct, updateProduct, deleteProduct
)
from utilities.validation import (
    isAdmin, isValidUsername, isValidOrderStatus, isValidDate, isValidPrice,
    isValidQuantity, isValidCourse, isValidSize, isEmptyInput, isExistingIngredient,
    isValidContactNumber
)
from utilities.constants import (
    VALID_ORDER_STATUSES, VALID_MEAL_SIZES, VALID_MEAL_COURSES
)

def managerLogin():
    """
    Prompts the manager to login.

    Returns:
        bool: True if login is successful, False if manager opts to go back.
    """
    while True:
        print("\nPlease login to your administrator account.")
        print("Type 'back' if you would like to go back to the main menu.")

        adminUsername = input("Username: ")
        if adminUsername.lower() == "back":
            return False
        adminPassword = input("Password: ")
        if adminPassword.lower() == "back":
            return False
        if isAdmin(adminUsername, adminPassword):
            return True
        else:
            print("Invalid username or password, please try again.")

def managerMenu():
    """
    Display the manager's menu.

    Provides options for system administration, order management, financial management,
    inventory control, viewing customer feedback.

    Loops until the manager chooses to return to the main menu.
    """
    while True:
        print("\nWhat would you like to do?")
        print("1. System Administration")
        print("2. Order Management")
        print("3. Financial Management")
        print("4. Inventory Control")
        print("5. Customer Feedback")
        print("6. Return to main menu")

        managerMenuSelection = input(">")

        if managerMenuSelection == "1":
            while True:
                print("\nWhat would you like to do?")
                print("1. Check details of existing user accounts")
                print("2. Modify details of an existing user account")
                print("3. Delete a user account")
                print("4. Return to previous menu")

                systemAdminSelection = input(">")

                if systemAdminSelection == "1":
                    searchUsername = input("Enter the username of the user that you would like to check: ")
                    showUser(searchUsername)
                elif systemAdminSelection == "2":
                    currentUsername = input("Enter the username of the user that you would like to modify: ")
                    newUsername = input("Enter the new username (Leave blank if you want this unchanged): ")
                    if not isValidUsername(newUsername) and newUsername != "":
                        print("Invalid username. Username must be alphanumeric and not already taken.")
                        continue
                    newContactNumber = input("Enter the new contact number of the user (without '-'): ")
                    if not isValidContactNumber(newContactNumber) and newContactNumber != "":
                        print("Invalid contact number. Contact numbers must have no '-' characters and spaces, and not already taken.")
                        continue
                    changeUserDetails(currentUsername, newUsername, newContactNumber)
                elif systemAdminSelection == "3":
                    deletingAccUsername = input("Enter the username of the user that you would like to delete: ")
                    deleteUser(deletingAccUsername)
                elif systemAdminSelection == "4":
                    break
                else:
                    print("Invalid input! Please try again.")

        elif managerMenuSelection == "2":
            while True:
                print("\nWhat would you like to do?")
                print("1. Check order details")
                print("2. Updating order status")
                print("3. Return to previous menu")

                OrderMgmntSelection = input(">")

                if OrderMgmntSelection == "1":
                    checkOrderID = input("Enter the order ID of the order that you would like to check: ")
                    checkOrder(checkOrderID)
                elif OrderMgmntSelection == "2":
                    refOrderID = input("Enter the order ID of the order that you would like to update: ")
                    newOrderStatus = input("Enter the new order status: ")
                    if not isValidOrderStatus(newOrderStatus):
                        print(f"Invalid order status! Valid order statuses are: {', '.join(VALID_ORDER_STATUSES)}")
                        continue
                    updateOrderStatus(refOrderID, newOrderStatus)
                elif OrderMgmntSelection == "3":
                    break
                else:
                    print("Invalid input! Please try again.")

        elif managerMenuSelection == "3":
            while True:
                print("\nWhat would you like to do?")
                print("1. Calculate revenue")
                print("2. Calculate expenses")
                print("3. Create expenses")
                print("4. Update expenses")
                print("5. Delete expenses")
                print("6. Calculate profitability")
                print("7. Return to previous menu")

                FinanceMgmntSelection = input(">")

                if FinanceMgmntSelection == "1":
                    print("Enter the start and end date of your revenue calculation")
                    print("(Please write the date in the format of YYYY-MM-DD)")
                    startDate = input("StartDate: ")
                    if not isValidDate(startDate):
                        print("Invalid date format!")
                        continue
                    endDate = input("EndDate: ")
                    if not isValidDate(endDate):
                        print("Invalid date format!")
                        continue
                    revenueCalc(startDate, endDate)
                elif FinanceMgmntSelection == "2":
                    print("Enter the start and end date of your expenses calculation")
                    print("(Please write the date in the format of YYYY-MM-DD)")
                    startDate = input("StartDate: ")
                    if not isValidDate(startDate):
                        print("Invalid date format!")
                        continue
                    endDate = input("EndDate: ")
                    if not isValidDate(endDate):
                        print("Invalid date format!")
                        continue
                    expensesCalc(startDate, endDate)
                elif FinanceMgmntSelection == "3":
                    expenseType = input("Enter the type of expense: ")
                    if isEmptyInput(expenseType):
                        print("This field is required. Please enter a value.")
                        continue
                    expenseAmount = input("Enter the amount of expenses: ")
                    if not isValidPrice(expenseAmount):
                        print("Invalid input. Expense amount must be a whole number or decimal, and must not be less than 0.")
                        continue
                    createExpenses(expenseType, expenseAmount)
                elif FinanceMgmntSelection == "4":
                    expenseID = input("Enter the expenseID of the expense that you would like to update: ")
                    newExpenseType = input("Enter the new expense type: ")
                    newExpenseAmount = input("Enter the new expense amount: ")
                    if not isValidPrice(newExpenseAmount) and newExpenseAmount != "":
                        print("Invalid input. Expense amount must be a whole number or decimal, and must not be less than 0.")
                        continue
                    updateExpenses(expenseID, newExpenseType, newExpenseAmount)
                elif FinanceMgmntSelection == "5":
                    expenseID = input("Enter the expenseID of the expense that you would like to delete: ")
                    deleteExpenses(expenseID)
                elif FinanceMgmntSelection == "6":
                    print("Enter the start and end date of your profitability calculation")
                    print("(Please write the date in the format of YYYY-MM-DD)")
                    startDate = input("StartDate: ")
                    if not isValidDate(startDate):
                        print("Invalid date format!")
                        continue
                    endDate = input("EndDate: ")
                    if not isValidDate(endDate):
                        print("Invalid date format!")
                        continue
                    profitabilityCheck(startDate, endDate)
                elif FinanceMgmntSelection == "7":
                    break
                else:
                    print("Invalid input! Please try again.")

        elif managerMenuSelection == "4":
            while True:
                print("What would you like to do?")
                print("1. Add new ingredient")
                print("2. Update existing ingredient")
                print("3. Delete an ingredient")
                print("4. Record purchase of ingredient")
                print("5. Add new product")
                print("6. Update existing product")
                print("7. Delete a product")
                print("8. Return to previous menu")

                InvCtrlSelection = input(">")

                if InvCtrlSelection == "1":
                    ingredientName = input("Enter the name of the new ingredient: ")
                    if isEmptyInput(ingredientName):
                        print("This field is required. Please enter a value.")
                        continue
                    elif isExistingIngredient(ingredientName):
                        print("Invalid ingredient name. Ingredient name must not already exist.")
                        continue
                    ingredientQuantity = input("Enter the quantity of the new ingredient: ")
                    if not isValidQuantity(ingredientQuantity):
                        print("Invalid quantity. Quantity must be a decimal or a whole number, and must not be less than 0.")
                        continue
                    ingredientMeasurement = input("Enter the measurement unit of the new ingredient: ")
                    if isEmptyInput(ingredientMeasurement):
                        print("This field is required. Please enter a value.")
                        continue
                    createIngredient(ingredientName, ingredientQuantity, ingredientMeasurement)
                elif InvCtrlSelection == "2":
                    ingredientName = input("Enter the name of the ingredient that you would like to update: ")
                    newQuantity = input("Enter the new quantity of the ingredient: ")
                    if not isValidQuantity(newQuantity) and newQuantity != "":
                        print("Invalid quantity. Quantity must be a decimal or a whole number, and must not be less than 0.")
                        continue
                    newMeasurementUnit = input("Enter the new measurement unit of the ingredient: ")
                    updateIngredient(ingredientName, newQuantity, newMeasurementUnit)
                elif InvCtrlSelection == "3":
                    ingredientName = input("Enter the name of the ingredient that you would like to delete: ")
                    deleteIngredient(ingredientName)
                elif InvCtrlSelection == "4":
                    ingredientName = input("Enter the name of the ingredient purchased: ")
                    if isEmptyInput(ingredientName):
                        print("This field is required. Please enter a value.")
                        continue
                    elif not isExistingIngredient(ingredientName):
                        print("This ingredient does not exist. Please try again.")
                        continue
                    quantityPurchased = input(f"Enter the purchased quantity of the ingredient with unit {retrieveUnit(ingredientName)}: ")
                    if not isValidQuantity(quantityPurchased):
                        print("Invalid quantity. Quantity must be a decimal or a whole number, and must not be less than 0.")
                        continue
                    totalCost = input("Enter the total cost of the ingredients: ")
                    if not isValidPrice(totalCost):
                        print("Invalid input. Total cost must be a whole number or decimal, and must not be less than 0.")
                        continue
                    purchaseIngredient(ingredientName, quantityPurchased, totalCost)
                elif InvCtrlSelection == "5":
                    newProductName = input("Enter the name of the new product: ")
                    if isEmptyInput(newProductName):
                        print("This field is required. Please enter a value.")
                        continue
                    size = input("Enter the size of the new product: ")
                    if not isValidSize(size):
                        print(f"Invalid input. Valid product sizes are: {', '.join(VALID_MEAL_SIZES)}")
                        continue
                    price = input("Enter the price of the new product: ")
                    if not isValidPrice(price):
                        print("Invalid input. Price must be a whole number or decimal, and must not be less than 0.")
                        continue
                    course = input("Enter the course of the product: ")
                    if not isValidCourse(course):
                        print(f"Invalid meal course! Valid meal courses are: {', '.join(VALID_MEAL_COURSES)}")
                        continue
                    createProduct(newProductName, size, price, course)
                elif InvCtrlSelection == "6":
                    productName = input("Enter the name of the product that you would like to update: ")
                    newSize = input("Enter the new size of the product: ")
                    if not isValidSize(newSize) and newSize != "":
                        print(f"Invalid input. Valid product sizes are: {', '.join(VALID_MEAL_SIZES)}")
                        continue
                    newPrice = input("Enter the new price of the product: ")
                    if not isValidPrice(newPrice) and newPrice != "":
                        print("Invalid input. Price must be a whole number or decimal, and must not be less than 0.")
                        continue
                    newCourse = input("Enter the new course of the product: ")
                    if not isValidCourse(newCourse) and newCourse != "":
                        print(f"Invalid meal course! Valid meal courses are: {', '.join(VALID_MEAL_COURSES)}")
                        continue
                    updateProduct(productName, newSize, newPrice, newCourse)
                elif InvCtrlSelection == "7":
                    productName = input("Enter the name of the product that you would like to delete: ")
                    deleteProduct(productName)
                elif InvCtrlSelection == "8":
                    break
                else:
                    print("Invalid input! Please try again.")

        elif managerMenuSelection == "5":
            print("\nEnter the start and end of the date range of feedbacks that you would like to view: ")
            print("(Please write the date in the format of YYYY-MM-DD)")
            print("Enter 'back' to return to the previous menu.")

            startDate = input("Start Date: ")
            if not isValidDate(startDate):
                print("Invalid date format!")
                continue
            endDate = input("End Date: ")
            if not isValidDate(endDate):
                print("Invalid date format!")
                continue

            viewFeedback(startDate, endDate)

        elif managerMenuSelection == "6":
            break

        else:
            print("Invalid input! Please try again.")