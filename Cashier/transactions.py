def Menu():
    menu = {}
    with open("data/menu_items_with_discounts.txt", 'r') as file:
        for line in file:
            parts = [x.strip() for x in line.strip().split(',')]
            if len(parts) == 6:
                item_id, name, size, orig_price, discount, final_price = parts
                menu[item_id] = {
                    "name": name,
                    "size": size,
                    "original_price": float(orig_price),
                    "discount": float(discount),
                    "final_price": float(final_price)
                }
    return menu

def read_sales_file():
    total_sales = 0
    item_sales = {}

    try:
        with open("Cashier/sales.txt", 'r') as file:
            lines = file.readlines()
            for line in lines:
                line = line.strip()
                if line.startswith("total_sales:"):
                    total_sales = float(line.split(":")[1].strip())
                elif line.startswith("item_sales:"):
                    continue  # skip header
                elif ':' in line and not line.startswith("most_") and not line.startswith("least_"):
                    item_id, count = line.split(":")
                    item_sales[item_id.strip()] = str(count.strip())
    except FileNotFoundError:
        print("File Does Not Exist")
        pass

    return total_sales, item_sales


def write_sales_file(total_sales, item_sales):
    menu = Menu()  # Load the current menu to get item names

    with open("Cashier/sales.txt", 'w') as sales_file:
        sales_file.write(f"total_sales: {total_sales:.2f}\n")
        sales_file.write("item_sales:\n")

        # Filter only item_ids that exist in the menu
        valid_sales = {item_id: count for item_id, count in item_sales.items() if item_id in menu}

        for item_id, count in valid_sales.items():
            name = menu[item_id]["name"]
            sales_file.write(f"{name} ({item_id}): {count}\n")

        if valid_sales:
            most_popular_id = max(valid_sales, key=valid_sales.get)
            least_popular_id = min(valid_sales, key=valid_sales.get)
            sales_file.write(f"most_popular: {menu[most_popular_id]['name']} ({most_popular_id})\n")
            sales_file.write(f"least_popular: {menu[least_popular_id]['name']} ({least_popular_id})\n")


def final_transaction():
    menu = Menu()
    cus_name = str(input("\nEnter Customer Name ")).strip()
    table_num = (input("Enter Customer Table Num (EG: T01) ")).strip()
    item_input = (input("Enter ID of the Dishes Ordered (EG; 001, 002, 003) ")).strip()
    item_ids = [x.strip() for x in item_input.split(',') if x.strip() in menu]

    if not item_ids:
        print("No valid item IDs entered. Try again.")
        return

    total = 0
    print("\n=== ORDER DETAILS ===")
    print(f"{'ID':<5} {'Name':<20} {'Size':<10} {'Price':<10} {'Discount':<10} {'Final Price':<12}")
    print("-" * 75)
    for item_id in item_ids:
        item = menu[item_id]
        size = f"({item['size']})"
        print(
            f"{item_id:<5} {item['name']:<20} {size:<10} RM{item['original_price']:<8.2f} RM{item['discount']:<8.2f} RM{item['final_price']:<.2f}")
        total += item['final_price']

    while True:
        print("\nPromo Code Available \nCode: Student \nCode: Baby \nCode: Senior \nCode: Employee \nPress 0 if no Promocode Applied")
        promo = input("Enter Promo Code if Necessary (EG: Student) ").strip().lower()

        if promo == "student":
            final_price = total * 0.90
            print(f"\nTotal After Student Discount: RM{final_price:.2f}")
            break
        elif promo == "baby":
            final_price = total * 0.50
            print(f"\nTotal After Baby Discount: RM{final_price:.2f}")
            break
        elif promo == "senior":
            final_price = total * 0.50
            print(f"\nTotal After Senior Discount: RM{final_price:.2f}")
            break
        elif promo == "employee":
            final_price = 0
            print(f"\nTotal After Employee Discount: RM{final_price:.2f}")
            break
        elif promo == "0":
            final_price = total
            print(f"\nTotal After NO Discount: RM{final_price:.2f}")
            break
        else:
            print("Invalid Input, Please Re-Enter")
            return True

    total_sales, item_sales = read_sales_file()
    total_sales += final_price
    for item in item_ids:
        item_sales[item] = item_sales.get(item, 0) + 1
    write_sales_file(total_sales, item_sales)

    print("\n========================== RECEIPT ==============================")
    print("===================== WINSKON'S RESTAURANT ======================")
    from datetime import datetime
    print(f"Date & Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Customer Name : {cus_name}")
    print(f"Table Number  : {table_num}")
    item_display = [f"{menu[i]['name']} {menu[i]['size']}" for i in item_ids]
    print("Dish Name     :", item_display[0])
    for item in item_display[1:]:
        print("              :", item)
    print(f"Items         : {item_input}")
    print(f"SubTotal      : RM{final_price:.2f}")
    print("STATUS        : PAID")
    print("=================================================================")
    print("================= PLEASE COME AGAIN THANK YOU ==================\n")

    print("1. Return To Previous Menu")
    print("2. Perform Another Order")
    payment_end = input("Please Enter an Option (1 or 2): ").strip()
    if payment_end == "1":
        pass
    elif payment_end == "2":
        final_transaction()
    else:
        print("Invalid Input, Please Try Again")
        return

def CheckoutPage():
    while True:
        print("\n=== CHECKOUT PAGE ===")
        print("\nPress 'NEW' for New Customer Order")
        print("Press 'BACK' to return to Main Menu")
        choice = str(input("Please Select an Option ").strip().upper())
        if choice == "NEW":
            final_transaction()
        elif choice == "BACK":
            break
        else:
            print("Invalid Option, Please Re-Enter  ")
            continue



