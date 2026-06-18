from Cashier.manage_discount import discountMenu




# ==== FUNCTION TO DISPLAY MENU BY CATEGORY ====
def display_menu(category):
    try:
        with open("data/menu.txt", "r") as file:
            if category:
                print(f"\n=== {category.upper()} MENU ===")
            else:
                print("\n=== FULL MENU ===")

            # this prints the header of the table
            print(f"{'ID':<5}\t{'Name':20}\t{'Size':<10}\t{'Price':<8}\t{'Category:'}\t{'Popularity'}")
            print("-" * 80)

            for line in file:
                parts = line.strip().split(", ")
                item_id, name, size, price, item_category, popularity = parts
                if not category or item_category.lower() == category.lower():  # Fix: handle no category passed
                    print(
                        f"{item_id:<5}\t{name:<20}\t{size:<10}\tRM{float(price):<8.2f}\t{item_category:<10}\t{popularity}")
    except FileNotFoundError:
        print("Error: menu.txt not found!")


# ==== FUNCTION TO SEARCH MENU BY KEYWORD ====
def search_menu(keyword):
    try:
        with open("data/menu.txt", "r") as file:
            found = False
            print(f"\nSEARCH RESULTS FOR: '{keyword}'")

            # this prints the header of the table
            print(f"{'ID':<5}\t{'Name':20}\t{'Size':<9}\t{'Price':<8}\t{'Category:<10'}\t{'Popularity'}")
            print("-" * 80)

            for line in file:
                parts = line.strip().split(", ")
                item_id, name, size, price, item_category, popularity = parts
                if keyword.lower() in name.lower():
                    print(
                        f"{item_id:<5}\t{name:<20}\t{size:<10}\tRM{float(price):<8.2f}\t{item_category:<10}\t{popularity}")
                    found = True
            if not found:
                print("No items matched your search.")
    except FileNotFoundError:
        print("Error: menu.txt not found!")


# ==== FUNCTION TO FILTER BY PRICE ====
def filter_by_price_range():
    try:
        min_price = float(input("Enter minimum price (RM): "))
        max_price = float(input("Enter maximum price (RM): "))
        print(f"\n=== ITEMS FROM RM{min_price:.2f} TO RM{max_price:.2f} ===")

        with open("data/menu.txt", "r") as file:
            found = False
            print(f"{'ID':<5}\t{'Name':20}\t{'Size':<10}\t{'Price':<8}\t{'Category:'}\t{'Popularity'}")
            print("-" * 80)
            for line in file:
                parts = line.strip().split(", ")
                item_id, name, size, price, item_category, popularity = parts
                price = float(price)
                if min_price <= price <= max_price:
                    print(
                        f"{item_id:<5}\t{name:<20}\t{size:<10}\tRM{float(price):<8.2f}\t{item_category:<10}\t{popularity}")
                    found = True
            if not found:
                print("No items found in this price range. ")
    except ValueError:
        print("Invalid input. Please enter numbers.")


# ==== FUNCTION TO FILTER BY POPULARITY ====
def filter_by_popularity():
    try:
        items = []
        with open("data/menu.txt", "r") as file:
            for line in file:
                parts = line.strip().split(", ")
                if len(parts) != 6:
                    continue  # skip malformed lines
                item_id, name, size, price, item_category, popularity = parts
                items.append((item_id, name, size, float(price), item_category, int(popularity)))

        # Sort by popularity in descending order
        top_items = sorted(items, key=lambda x: x[5], reverse=True)[:5]

        print("\n=== TOP 5 MOST POPULAR ITEMS ===")

        # this prints the header of the table
        print(f"{'ID':<5}\t{'Name':20}\t{'Size':<10}\t{'Price':<8}\t{'Category:'}\t{'Popularity'}")
        print("-" * 80)
        for parts in top_items:
            item_id, name, size, price, item_category, popularity = parts
            print(f"{item_id:<5}\t{name:<20}\t{size:<10}\tRM{float(price):<8.2f}\t{item_category:<10}\t{popularity}")
    except FileNotFoundError:
        print("menu.txt not found.")


# ==== MAIN PAGE FOR CASHIER ====
def cashier_main_page():
    while True:
        print("\n=== CASHIER SYSTEM ===")
        print("PRESS 1 To Display Products")
        print("PRESS 2 To Manage Discounts")
        print("PRESS 3 To Complete Transaction")
        print("PRESS 4 To Generate Report")
        print("PRESS 5 To Exit")

        main_choice = input("\nSelect an option (1-5): ").strip()

        if main_choice == "1":
            while True:
                print("\n=== FILTER BY CATEGORY ===")
                print("1. Main Courses")
                print("2. Sides")
                print("3. Beverages")
                print("4. Desserts")
                print("5. Search By Keywords")
                print("6. Price Range")
                print("7. Item Popularity")
                print("0. Return to Main Menu")

                category_choice = input("\nChoose category (0-7): ").strip()

                if category_choice == "0":
                    break
                elif category_choice == "1":
                    display_menu("Main")
                elif category_choice == "2":
                    display_menu("Side")
                elif category_choice == "3":
                    display_menu("Beverage")
                elif category_choice == "4":
                    display_menu("Dessert")
                elif category_choice == "5":
                    keyword = input("Enter keyword to search: ").strip()
                    search_menu(keyword)
                elif category_choice == "6":
                    filter_by_price_range()
                elif category_choice == "7":
                    filter_by_popularity()
                else:
                    print("Invalid choice. Try again.")

                # input("\nEnter to Return to 'Filter by Category' ")

        elif main_choice == "2":
            discountMenu()

        elif main_choice == "3":
            from Cashier.transactions import CheckoutPage
            if CheckoutPage():
                return

        elif main_choice == "4":
            from Cashier.generate_report import salesreport
            salesreport()
            break

        elif main_choice == "5":
            print("Exiting System...")
            break

        else:
            print("INVALID OPTION, PLEASE RE-ENTER")


# ==== PROGRAM ENTRY POINT ====
def entry():
    while True:
        print("Welcome to Winskon's Restaurant!")
        cashiername = input("Please Enter Cashier's Name: ").strip()
        print(f"Hi {cashiername}!")
        cashier_main_page()
