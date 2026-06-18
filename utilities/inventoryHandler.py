from datetime import date

def findIngredient(ingredientName):
    """
    Checks if the specified ingredient exists in the inventory file.

    Args: ingredientName (str): The ingredient's name.

    Returns: True if the ingredient exists in the inventory file, False if the ingredient name is blank.
    """
    if ingredientName == "":
        return False
    with open("data/inventory.txt", "r") as file:
        fileContent = file.readlines()
        for line in fileContent:
            if line.split(",")[1] == ingredientName:
            # line.split(",")[1] refers to the current line's ingredient name.
                return True

def retrieveUnit(ingredientName):
    """
    Search for the specified ingredient's measurement unit in the inventory file

    Args: ingredient (str): The ingredient's name.

    Returns: A string containing the ingredient's measurement unit.
    """
    with open("data/inventory.txt", "r") as file:
        fileContent = file.readlines()
        for line in fileContent:
            if line.split(",")[1] == ingredientName:
            # line.split(",")[1] refers to the current line's ingredient name.
                return line.split(",")[-1].strip()
                # line.split(",")[-1] refers to the current line's ingredient measurement unit.


def createIngredient(ingredientName, quantity, measurementUnit):
    """
    Creates an ingredient record based on name, quantity, and measurement unit of the ingredient.

    Args:
        ingredientName (str): Name of the ingredient.
        quantity (str): Quantity of the ingredient.
        measurementUnit (str): Measurement unit of the ingredient.
    """
    with open("data/inventory.txt", "a+") as file:
        file.seek(0)
        fileContent = file.readlines()
        lastIngredientID = int(fileContent[-1].split(",")[0])
        # Initialize a variable that contains the last ingredient ID used in the inventory file.
        # fileContent[-1].split(",")[0] finds the last ingredient record of the file,
        # split it into a list of attributes, then find the ingredient ID used.
        file.write(f"{lastIngredientID + 1:03d},{ingredientName},{quantity},{measurementUnit}\n")
        # Ingredient ID of the new record: incremented from the last ingredient ID, zero-padded to 3 digits (e.g.: "004")
    print("Ingredient Created!")

def updateIngredient(ingredientName, newQuantity, newMeasurementUnit):
    """
    Update a specified ingredient record's details in the inventory.txt file.

    Args:
        ingredientName (str): The name of the specified ingredient.
        newQuantity (str): The updated quantity for the ingredient record.
        newMeasurementUnit (str): The updated measurement unit for the ingredient record.
    """
    if findIngredient(ingredientName):
        with open("data/inventory.txt", "r") as file:
            fileContent = file.read()
            lines = fileContent.splitlines()
        with open("data/inventory.txt", "w") as file:
            for line in lines:
                ingredientAttribute = line.split(",")
                # Split the line into a list of attributes of the ingredient record.
                if ingredientAttribute[1] == ingredientName:
                # ingredientAttribute[1] is the name of the ingredient record.
                    file.write(f"{ingredientAttribute[0]}"
                               f",{ingredientName}"
                               f",{newQuantity if newQuantity != "" else ingredientAttribute[2]}"
                               f",{newMeasurementUnit if newMeasurementUnit != "" else ingredientAttribute[3]}\n")
                    # Overwrite the expense record with updated attributes.
                    # If the new type or new amount is unspecified (blank string),
                    # then the old attribute is instead written in place.
                else:
                    file.write(line + "\n")
        print("Ingredient Updated!")
    else:
        print("Ingredient not found!")

def deleteIngredient(ingredientName):
    """
    Remove a specified ingredient record from the inventory file.

    Args: ingredientName (str): Name of the inventory record.
    """
    if findIngredient(ingredientName):
        with open("data/inventory.txt", "r") as file:
            fileContent = file.readlines()
        with open("data/inventory.txt", "w") as file:
            ingredientIDtracker = 0
            # Initialize an integer variable used to track the current ingredientID,
            # which ensures that all ingredientID will not skip in steps.
            # (e.g. '003' becomes '002' if '001' was deleted)
            ingredientDeleted = False
            # Initialize a bool variable that checks if the specified ingredient record has been deleted.
            for line in fileContent:
                if line.split(",")[1] == ingredientName:
                # line.split(",")[1] returns the ingredientName of the current ingredient record.
                    ingredientIDtracker = int(line.split(",")[0])
                    # Update the ingredientID tracker to match the ingredientID of the specified ingredient record.
                    ingredientDeleted = True
                    continue
                elif ingredientDeleted:
                    file.write(f"{str(ingredientIDtracker).zfill(3)},{line[4:]}")
                    ingredientIDtracker += 1
                    # Subsequent records after the deleted record is written with this format:
                    # The updated ID zero-padded to 3 digits, followed by the details of the record.
                else:
                    file.write(line)
        print("Ingredient Deleted!")
    else:
        print("Ingredient not found!")

def purchaseIngredient(ingredientName, quantityPurchased, ingredientCost):
    """
    Creates an ingredient purchase record (aka ingredient expense) based on specified ingredient name, purchased
    quantity, and total cost of the purchase.

    Args:
        ingredientName (str): Name of the ingredient.
        quantityPurchased (str): Purchased quantity of the ingredient.
        ingredientCost (str): Total cost of the ingredient.
    """
    purchaseDate = date.today().isoformat()
    # Initialize a variable that contains the current date when the function is called.
    with open("data/inventoryExpenses.txt", "a") as file:
        file.write(f"{purchaseDate},{ingredientName},{quantityPurchased},{float(ingredientCost):.2f}\n")
        # Write the record in the inventoryExpenses.txt file.
    with open("data/inventory.txt", "r") as file:
        fileContent = file.readlines()
    with open("data/inventory.txt", "w") as file:
        for line in fileContent:
            ingredientDetails = line.split(",")
            # Split the line into a list of attributes of the ingredient record.
            if ingredientDetails[1] == ingredientName:
                # ingredientDetails[1] is the name of the ingredient.
                ingredientDetails[2] = str(float(ingredientDetails[2]) + float(quantityPurchased))
                # ingredientDetails[2] is the quantity of the ingredient.
                # Update the quantity of the ingredient by adding the purchased quantity.
                file.write(",".join(ingredientDetails))
            else:
                file.write(line)
    print("Ingredient purchase recorded!")