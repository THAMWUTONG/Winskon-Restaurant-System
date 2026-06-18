from utilities.constants import VALID_MEAL_COURSES

def findProduct(productName=None, productID=None):
    """
    Checks if the specified product exists in the inventory file.

    Args:
        productName (str): The product's name.
        productID (str): The product's 3-digit ID.

    Returns: True if the product exists in the inventory file, False if the productName or productID is blank.
    """
    if productName == "" or productID == "":
        return False
    else:
        with open("data/menu.txt", "r") as file:
            fileContent = file.readlines()
            for line in fileContent:
                if line.split(", ")[1] == productName or line.split(", ")[0] == productID:
                    return True

def createProduct(newProductName, size, price, course):
    """
    Creates a new product with its information (meal size, price, and the meal course).

    Args:
        newProductName (str): The name of the new product.
        size (str): The meal portion.
        price (str): The price of the meal.
        course (str): The meal course.
    """
    with open("data/menu.txt", "a+") as file:
        file.seek(0)
        fileContent = file.readlines()
        lastProductID = int(fileContent[-1].split(", ")[0])
        # Initialize a variable that contains the last product ID used in the menu file.
        # fileContent[-1].split(",")[0] finds the last product record of the file,
        # split it into a list of attributes, then find the product ID used.
        file.write(f"{lastProductID + 1:03d}, {newProductName}, {size}, {float(price):.2f}, {course}, 0\n")
        # ID of the new record: incremented from the last product ID, zero-padded to 3 digits (e.g.: "004")
        # The favorability rating (starts at 0 by default) is added at the end of the line.
    with open("data/menu_items_with_discounts.txt", "a+") as file:
        file.seek(0)
        fileContent = file.readlines()
        lastProductID = int(fileContent[-1].split(", ")[0])
        # Initialize a variable that contains the last product ID used in the discount menu file.
        # fileContent[-1].split(",")[0] finds the last product record of the file,
        # split it into a list of attributes, then find the product ID used.
        file.write(f"{lastProductID + 1:03d}, {newProductName}, {float(price):.2f}, 0.00, {float(price):.2f}\n")
        # ID of the new record: incremented from the last product ID, zero-padded to 3 digits (e.g.: "004")
        # The 0.00 at the 3rd index position is the available discount for the product, this always starts at 0.
    print("Product created!")

def updateProduct(productName, newSize, newPrice, newCourse):
    """
    Update a specified product's details in the menu.txt file.

    Args:
        productName (str): The name of the specified product.
        newSize (str): The updated meal size of the product.
        newPrice (str): The updated price of the product.
        newCourse (str): The updated meal course of the product.
    """
    if findProduct(productName):
        with open("data/menu.txt", "r") as file:
            fileContent = file.read()
            lines = fileContent.splitlines()
        with open("data/menu.txt", "w") as file:
            for line in lines:
                productAttribute = line.split(", ")
                # Split the line into a list of attributes of the product.
                if productAttribute[1] == productName:
                # ingredientAttribute[1] is the name of the product.
                    file.write(f"{productAttribute[0]}"
                               f", {productName}"
                               f", {newSize if newSize != "" else productAttribute[2]}"
                               f", {newPrice if newPrice != "" else productAttribute[3]}"
                               f", {newCourse if newCourse != "" else productAttribute[4]}"
                               f", {productAttribute[-1]}\n")
                # Overwrite the expense record with updated attributes.
                # If the new type or new amount is unspecified (blank string),
                # then the old attribute is instead written in place.
                else:
                    file.write(line + "\n")
        print("Product details updated!")
    else:
        print("Product not found!")

def deleteProduct(productName):
    """
    Remove a specified product from the inventory file.

    Args: productName (str): Name of the product.
    """
    if findProduct(productName):
        with open("data/menu.txt", "r") as file:
            fileContent = file.readlines()
        with open("data/menu.txt", "w") as file:
            for line in fileContent:
                if line.split(", ")[1] == productName:
                # line.split(",")[1] returns the ingredientName of the current ingredient record.
                    continue
                else:
                    file.write(line)
        print("Product deleted!")
    else:
        print("Product not found!")

def displayMenu(menuChoice):
    """
    Display the product menu as a formatted table.

    Args: menuChoice (str): The selected meal course's menu to display.
    """
    menuDictionary = dict(zip(('1','2','3','4'), VALID_MEAL_COURSES))
    # Mapping numbers from 1 to 4 to each meal course, this is used to map the user input to corresponding meal courses
    displayedMenu = [f"{menuDictionary[menuChoice] + ' menu':^79}",
                     "-" * 80,
                     f"{'ID':<10} {'Name':<25} {'Size':<10} {'Price':<10} {'Item ranking on menu':<20}",
                     "-" * 80]
    # Declare a list variable that holds the header of the menu, any related menu item will be appended to the list later.
    with open("data/menu_items_with_discounts.txt", "r") as file:
        items = file.readlines()
        discountedPriceDict = {item.split(", ")[1]: item.split(", ")[-1].strip() for item in items}
        # Create a dictionary containing the menu items' names as keys, and the items' respective discount as value.
    with open("data/menu.txt", "r") as file:
        items = file.readlines()
        favorabilityRanking = sorted([(item.split(", ")[0], item.split(", ")[-1]) for item in items],
                                     key=lambda pair:pair[1], reverse=True)
        # Creates a list of tuples containing (item ID, favorability), then sort by the favorability in descending order.
        for item in items:
            itemID, itemName, itemSize, _, itemCourse, itemFavorability = item.split(", ")
            # Splitting the list and assigning each attribute to a variable (except price as the price reference is in the discounted menu).
            if itemCourse == menuDictionary[menuChoice]:
                displayedMenu.append(f"{itemID:<10}"
                                     f" {itemName:<25}"
                                     f" {itemSize:<10}"
                                     f" {'$' + discountedPriceDict[itemName]:<10}"
                                     f" {'#' + str(favorabilityRanking.index((itemID, itemFavorability))):<20}")
                # Append the matching item to the displayMenu list with menu formatting.
    print("\n".join(displayedMenu))