def cleaner__main_page(cleaner_id):
    while True:
        print("\n=========== Cleaner Menu ===========")
        print("1. View Tasks")
        print("2. Manage Tasks")
        print("3. Report Equipment")
        print("4. Provide Feedback")
        print("0. Exit To Main Menu")

        main_choice = input("Enter your choice (0-4): ").strip().lower()

        if main_choice == "1":
                from Cleaner.viewtask import viewtask
                viewtask()
                break
        elif main_choice == "2":
                from Cleaner.managetask import manage_task
                manage_task()
                break
        elif main_choice == "3":
                from Cleaner.equipments import equipments_main
                equipments_main()
                break
        elif main_choice == "4":
                from Cleaner.feedback import feedback_main
                feedback_main()
                break
        elif main_choice == "0":
            break
        else:
            print("Invalid Input, Please Re-Enter")


def load_credentials():
    credentials = {}
    try:
        with open ("Cleaner/credentials.txt", "r") as cred_file:
            for line in cred_file:
                line = line.strip()
                if line:
                    cleaner_id, password = line.split(",")
                    credentials[cleaner_id] = password
    except FileNotFoundError:
        print("Credential.txt not found")
    return credentials


def save_credential(cleaner_id, password):
    with open("Cleaner/credentials.txt", "a") as file:
        file.write(f"{cleaner_id},{password}\n")


def signup ():
    all_credentials = load_credentials()

    print("\n=========== Sign Up Page ============")
    cleanerid = input("Please Enter Your CleanerID: ").strip().lower()
    if cleanerid in all_credentials:
        print("ID already exists. Try logging in or choose another ID.\n")
        return
    password = input("Please Enter Your Password: ").strip().lower()
    save_credential(cleanerid, password)
    print("Account created successfully! You can now log in.\n")

def login ():
    all_credentials = load_credentials()

    print("\n=========== Log In Page ============")
    cleanerid = input("Please Enter Your CleanerID: ").strip().lower()
    password = input("Please Enter Your Password: ").strip().lower()
    if cleanerid in all_credentials and all_credentials[cleanerid] == password:
        print ("Login Successfully")
        cleaner__main_page(cleanerid)
    else:
        print("Invalid ID or Password, Please Re-Enter \n")

def cleaner_entry():
    while True:
        print("Hello Cleaner!")
        print("Welcome to Winskon's Restaurant!\n")
        print("1. Login ")
        print("2. Sign Up ")
        print("3. Exit ")
        choice = input ("Enter Your Choice (1-3) ").strip().lower()
        if choice == "1":
            login()
        elif choice == "2":
            signup()
        elif choice == "3":
            print("Goodbye, Exiting...")
            break
        else:
            print("Invalid Choice, Please Re-Enter ")
