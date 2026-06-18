def findUser(username):
    """
    Checks if the specified user exists.

    Args: username (str): The user's username.

    Returns: True if the username exists, False if the username is blank.
    """
    if username ==  "":
            return False
    with open("data/users.txt", "r") as file:
        fileContent = file.readlines()
        userFound = False
        for line in fileContent:
            userDetails = line.strip().split("|")
            if userDetails[0] == username:
                userFound = True
        return userFound

def registerUser(username, password, accountName, contactNumber):
    """
    Create a new user along with its credentials in the users.txt file.

    Args:
        username (str): The user's username.
        password (str): The user's password.
        accountName (str): The user's alias.
        contactNumber (str): The user's contact number.
    """
    with open("data/users.txt", "a") as file:
        file.write(f"{username}|{password}|{accountName}|{contactNumber}\n")
    print("User registered!")

def showUser(username):
    """
    Show a user's details based on specified username.

    Args: username (str): The user's username.
    """
    if findUser(username) == True:
        with open("data/users.txt", "r") as file:
            users = file.readlines()
            for user in users:
                userDetails = user.split("|")
                if userDetails[0] == username:
                    accountHolder, contactNumber = userDetails[2], userDetails[3].strip()
                    print(f"The account '{username}' is owned by {accountHolder} and has a contact number {contactNumber}")
    else:
        print("User not found!")

def changeUserDetails(oldUsername, newUsername, newContactNumber, newPassword="", newAccountName=""):
    """
    Update a user's details in the users.txt file.

    Args:
        oldUsername (str): The user's current username.
        newUsername (str): The user's new username.
        newContactNumber (str): The user's new contact number.
        newPassword (str): The user's new password.
        newAccountName (str): The user's new alias.
    """
    if findUser(oldUsername) == True:
        with open("data/users.txt", "r") as file:
            users = file.readlines()
        with open("data/users.txt", "w") as file:
            for user in users:
                if not user.startswith(f"{oldUsername}|"):
                    file.write(user)
                else:
                    userDetails = user.strip().split("|")
                    file.write(f"{newUsername if newUsername != "" else oldUsername}|{newPassword if newPassword.strip() != "" else userDetails[1]}|{newAccountName if newAccountName.strip() != "" else userDetails[2]}|{newContactNumber if newContactNumber.strip() != "" else userDetails[3]}\n")
        print("User details updated successfully!")
    else:
        print("User not found!")

def deleteUser(username):
    """
    Delete a user from the users.txt file.

    Args: username (str): The user's username.
    """
    if findUser(username) == True:
        with open("data/users.txt", "r") as file:
            users = file.readlines()
        with open("data/users.txt", "w") as file:
            for user in users:
                if not user.startswith(f"{username}|"):
                    file.write(user)
        print("User deleted!")
    else:
        print("User not found!")

def userLogin(username, password):
    """
    Verify if login credentials are correct during user login.

    Args:
        username (str): The user's username.
        password (str): The user's password.

    Returns: True if the username and password exists in users.txt, False otherwise.
    """
    with open("data/users.txt", "r") as file:
        fileContent = file.read()
        return f"{username}|{password}|" in fileContent