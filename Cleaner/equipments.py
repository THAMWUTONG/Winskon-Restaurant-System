def display_item():
    print ("\n============== Item ID  ===============")
    try:
        with open ("Cleaner/item.txt", "r") as item_file:
            print(item_file.read())
            equipments_main()
    except FileNotFoundError:
        print("item.txt not found")
        equipments_main()

def report_item():
    print("\n============= Report Item ==============")
    try:
        item_dict = {}
        with open ("Cleaner/item.txt", "r") as readitemtxt:
            for line in readitemtxt:
                parts = line.strip().split(": ")
                if len(parts) != 2:
                    continue
                itemid, itemname = parts
                item_dict[itemid.upper()] = itemname

        cleanerid = input("Please Enter Your Cleaner ID ").strip().upper()

        while True:
            itemid = input("Please Enter ID of Reported Item ").strip().upper()
            if itemid in item_dict:
                itemname = item_dict[itemid]
                break
            else:
                print("Invalid Item ID. Please try again.")

        content = input("Please Describe The Faulty Item ").strip()

        try:
            with open ("Cleaner/reportequip.txt", "w") as report_file:
                report_file.write(f"Cleaner ID: {cleanerid}\n")
                report_file.write(f"Item ID: {itemid}\n")
                report_file.write(f"Item Name: {itemname}\n")
                report_file.write(f"Description of Faulty Item: {content}\n\n")

            print("Thank You! Your Report Has Been Recorded\n")
            equipments_main()
        except FileNotFoundError:
            print("Cleaner/reportequip.txt not found")
            from Cleaner.cleaner_main import cleaner__main_page
            cleaner__main_page(cleaner_id=None)
    except FileNotFoundError:
        print("item.txt not found")
        from Cleaner.cleaner_main import cleaner__main_page
        cleaner__main_page(cleaner_id=None)

def equipments_main():
    print ("\n=========== Equipment Report ============")
    print("1. Display Item ID")
    print("2. Report Faulty Item")
    print("0. Exit to Main Menu")
    report = input("Please Select An Option (0-2) ")
    if report == "1":
        display_item()
    elif report == "2":
        report_item()
    elif report == "0":
        from Cleaner.cleaner_main import cleaner__main_page
        cleaner__main_page(cleaner_id=None)
    else:
        print("Invalid Input, Please Enter from 0-2")