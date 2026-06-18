from utilities.constants import VALID_ORDER_STATUSES, VALID_MEAL_SIZES, VALID_MEAL_COURSES
from utilities.inventoryHandler import findIngredient
from utilities.userHandler import findUser
from utilities.menuHandler import findProduct
import datetime

def isAdmin(username, password):
    """
    Verify admin credentials during admin login.

    Args:
        username (str): The admin's username.
        password (str): The admin's password.

    Returns: True if the admin's username and password match records in the adminCredentials.txt file, False otherwise.
    """
    with open("data/adminCredentials.txt", "r") as file:
        fileContent = file.readlines()
        for line in fileContent:
            adminDetails = line.split(":")
            if username == adminDetails[0] and password == adminDetails[1].strip():
                return True
    return False

def isValidUsername(username):
    """
    Checks if the specified username is valid.

    Args: username (str): The user's username.

    Returns: True if the username is alphanumeric and not already existing in users.txt, False otherwise.
    """
    return username.isalnum() and not findUser(username)

def isValidContactNumber(contactNumber):
    """
    Checks if the specified contact number is valid.

    Args: contactNumber (str): The user's contact number.

    Returns:
        True if the contact number contains only digits and does not already exist in users.txt.
        False if the contact number does not contain only digits or already exists in users.txt.
    """
    try:
        int(contactNumber)
        # Check if contactNumber contains only digits
    except ValueError:
        return False
    with open("data/users.txt", "r") as file:
        fileContent = file.read()
    return False if f"{contactNumber}\n" in fileContent else True


def isValidOrderStatus(status):
    """
    Check if the specified order status is valid.

    Args: status (str): The order's status.

    Returns: True if the order status belong in the valid order statuses, False otherwise.
    """
    return status in VALID_ORDER_STATUSES

def isValidDate(date):
    """
    Check if a date is valid.

    Args: date (str).

    Returns: True if the date follows YYYY-MM-DD format, else False.
    """
    try:
        datetime.datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def isValidPrice(price):
    """
    Check if a price is valid.

    Args: price (str).

    Returns: True if the price is either an integer or a float, and is greater than 0. False otherwise.
    """
    try:
        return True if float(price) >= 0 else False
    except ValueError:
        return False

def isValidQuantity(number):
    """
    Check if a given number is a valid quantity.

    Args: number (str).

    Returns: True if the number is either an integer or a float, and is greater than 0. False otherwise.
    """
    try:
        return True if float(number) >= 0 else False
    except ValueError:
        return False

def isValidCourse(course):
    """
    Check if a specified course is a valid meal course.

    Args: course (str): The meal course of the product.

    Returns: True if the meal course belongs in the valid meal courses, False otherwise.
    """
    return course in VALID_MEAL_COURSES

def isValidSize(size):
    """
    Check if a specified size is a valid meal portion.

    Args: size (str): The portion of the meal.

    Returns: True if the size belongs in the valid meal sizes, False otherwise.
    """
    return size in VALID_MEAL_SIZES

def isEmptyInput(value):
    """
    Check if a specific input is empty.

    Args: value(str)

    Returns: True if value is empty, False otherwise.
    """
    return value.strip() == ""

def isExistingIngredient(ingredientName):
    """
    Check if a specified ingredient already exists in the inventory file.

    Args: ingredientName (str): Name of the ingredient.

    Returns: True if the ingredientName already exist in the inventory.txt file, False otherwise.
    """
    return findIngredient(ingredientName)

def isValidProduct(productID):
    """
    Check if a specified product is valid.

    Args: productID (str): 3-digit ID of the product.

    Returns: True if the productID already exists in the menu.txt file, False otherwise.
    """
    return findProduct(productID=productID)

def isValidRating(rating):
    """
    Check if a specified number is a valid rating.

    Args: rating (str): An integer or float ranging from 1 to 5

    Returns:
        True if the rating number is an integer or a float ranging from 1 to 5.
        False if the rating number is not an integer or a float, or is not within the range from 1 to 5.
    """
    try:
        return 1 <= float(rating) <= 5
    except ValueError:
        return False