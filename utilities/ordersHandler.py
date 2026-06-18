import datetime

def findOrder(orderID):
    """
    Checks if the order exists in the orders file.

    Args: orderID (str): 4-digit ID of the order.

    Returns: True if the order exists in the orders file.
    """
    with open("data/orders.txt", "r") as file:
        fileContent = file.readlines()
        for line in fileContent:
            if line.startswith(orderID):
                return True
        
def checkOrder(orderID):
    """
    Search for the specified order and display the information of the order.

    Args: orderID (str): 4-digit ID of the order.
    """
    if findOrder(orderID):
        with open("data/orders.txt", "r") as file:
            fileContent = file.readlines()
            orderDetails = ""
            # Initialize a str variable that captures the details of the specified order.
            for line in fileContent:
                if line.startswith(orderID):
                    orderDetails = line
            detailsList = orderDetails.split("|")
            # Splits the captured details into a list.
            # detailsList format:
            # [0] Order ID
            # [1] Order Type
            # [2] Ordered Item
            # [3] Order Time
            # [4] Total Bill
            # [5] Customer Name
            # [6] Table Number
            # [7] Delivery Address
            # [8] Order Status
            print(f"Order ID: {detailsList[0]}\n"
                  f"Order Type: {detailsList[1]}\n"
                  f"Ordered Item: {detailsList[2]}\n"
                  f"Order Time: {detailsList[3]}\n"
                  f"Total Bill: {detailsList[4]}\n"
                  f"Customer Name: {detailsList[5]}\n"
                  f"Table Number: {detailsList[6]}\n"
                  f"Delivery Address: {detailsList[7]}\n"
                  f"Order Status: {detailsList[8]}")

    else:
        print("OrderID not found!")

def updateOrderStatus(orderID, newOrderStatus):
    """
    Update a specified order's status.

    Args:
        orderID (str) = 4-digit ID of the order.
        newOrderStatus = Updated status of the order.
    """
    if findOrder(orderID):
        with open("data/orders.txt", "r") as file:
            fileContent = file.readlines()
        with open("data/orders.txt", "w") as file:
            for line in fileContent:
                if line.startswith(orderID):
                    newline = line.split("|")[:-1] + [newOrderStatus + "\n" if newOrderStatus != "" else line.split("|")[-1]]
                    # Overwrite the specified order with the current order attributes and the new order status.
                    # If a new order status is not specified, then the old status is written in place instead.
                    file.write("|".join(newline))
                    # Write the updated order into the file.
                else:
                    file.write(line)
    else:
        print("OrderID not found!")

def cartManager(userCart, itemToAdd=None, quantity=None, itemToRemove=None):
    """
    Add or remove specified items to a customer's cart

    Args:
        userCart (list) = A customer's cart with table headers.
        itemToAdd (str) = The name of the item to be added.
        quantity (str) = The quantity of the item to be added.
        itemToRemove (str) = The name of the item to be removed.
    """
    if itemToAdd and quantity:
        with open("data/menu_items_with_discounts.txt", "r") as file:
            items = file.readlines()
            for item in items:
                itemID, itemName, itemSize, _, _, itemPrice = item.split(", ")
                if itemToAdd == itemID:
                    userCart.append(f"{itemID:<10}"
                                    f" {itemName:<25}"
                                    f" {itemSize:<10}"
                                    f" {quantity:<10}"
                                    f" {float(itemPrice) * int(quantity):<10.2f}")
                    # Add the item to the user cart with the following format:
                    # Item ID: left-aligned with width 10
                    # Item Name: left-aligned with width 25
                    # Item Size: left-aligned with width 10
                    # Quantity: left-aligned with width 10
                    # Discounted item price: (itemPrice * quantity) left-aligned with width 10, 2-decimal places.

    elif itemToRemove:
        userCartCopy = userCart.copy()
        # Copy the user cart to avoid indexing issues when removing items.
        for line in userCartCopy:
            if line.startswith(itemToRemove):
                userCart.remove(line)
        print("Item removed!")

def confirmOrder(userCart, currentUser, tableNumber):
    """
    Creates an order based on the contents of a customer cart and table number.

    Args:
        userCart (list) = A customer's cart.
        currentUser (str) = The user or guest that created the cart.
        tableNumber (str) = The 3-digit table number of the customer's table.
    """
    orderedItemsList = userCart[4:]
    # Create a list containing only the items in the customer's cart.
    orderedItems = []
    # Initialize a list to hold the item name, size and quantity of each item in the cart.
    # This will be written into the orders file as part of an order.
    orderBill = 0.00
    # Initialize a float for calculating the total bill of the order.
    for item in orderedItemsList:
        orderedItems.append(f"{item[48:59].strip()} {item[37:48].strip()} {item[11:37].strip()}")
        # Each ordered item is sliced to obtain the following information:
        # item[48:59] = The item's quantity.
        # item[37:48] = The item's size.
        # item[11:37] = The item's name.
        orderBill += float(item[59:].strip())
        # item[59:] = The item's discounted price.
        with open("data/menu.txt", "r") as file:
            fileContent = file.readlines()
            # Open and read the menu file to obtain the item's current favorability.
        with open("data/menu.txt", "w") as file:
            for line in fileContent:
                # Search for the item's ID in the menu file.
                if line.startswith(item[:10].strip()):
                    newFavorability = int(line.split(", ")[-1].strip()) + 1
                    # Increment the favorability of the item.
                    file.write(", ".join(line.split(", ")[:-1]) + f", {newFavorability}\n")
                    # Overwrite the old menu entry.
                else:
                    file.write(line)
    with open("data/orders.txt", "a+") as file:
        file.seek(0)
        fileContent = file.readlines()
        lastOrderID = int(fileContent[-1].split("|")[0])
        # Initialize a variable that contains the last orderID used in the order file.
        # fileContent[-1].split("|")[0] finds the last order in the file,
        # split it into a list of attributes, then find the last orderID used.
        file.write(f"{lastOrderID + 1:04d}|Dine-in|{", ".join(orderedItems)}|{datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}|{orderBill:.2f}|{currentUser}|{tableNumber}|None|Preparing\n")
        print(f"Your order has been confirmed. Your order ID is {lastOrderID + 1:04d}")
