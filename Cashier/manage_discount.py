def discount():
    try:
        with open("data/menu_items_with_discounts.txt", "r") as file:
            print(f"\n=== DISCOUNT PAGE ===")
            print(f"{'ID':<5}\t{'Name':20}\t{'Size':<10}\t{'Price':<8}\t{'Discount':<10}\t{'Price After Discount'}")
            print("-" * 100)

            for line in file:
                parts = line.strip().split(", ")
                if len(parts) != 6:
                    print(f"Skipping malformed line: {line.strip()}")
                    continue
                item_id, name, size, price, discount, discounted_price = parts
                print(f"{item_id:<5}\t{name:<20}\t{size:<10}\tRM{float(price):<8.2f}\t{float(discount):<10.1f}\tRM{float(discounted_price):<8.2f}")
    except FileNotFoundError:
        print("Error: menu_items_with_discounts.txt not found!")


def add_discount():
    while True:
        print("\n=== DISCOUNT CHECKER ===")
        item_id = input("Please Enter Item ID: ").strip()
        found = False
        updated_lines = []

        try:
            with open("data/menu_items_with_discounts.txt", "r") as file:
                for line in file:
                    parts = [p.strip() for p in line.strip().split(",")]
                    if parts[0] == item_id:
                        found = True
                        name, size, price = parts[1], parts[2], float(parts[3])
                        current_discount = float(parts[4])
                        discounted_price = float(parts[5])

                        print("Item Found")
                        print(f"Current Discount for '{name}' ({size}): {current_discount}%")
                        print(f"Current Discounted Price: RM{discounted_price:.2f}")

                        try:
                            add_disc_choice = float(input("Enter new discount percentage (1–100): "))
                            if not 0 <= add_disc_choice <= 100:
                                print("Please enter a percentage from 1 to 100.")
                                return
                            new_discounted_price = price - (price * add_disc_choice / 100)

                            # Update this line with new discount and discounted price
                            updated_line = f"{item_id}, {name}, {size}, {price:.2f}, {(price * add_disc_choice/100):.2f}, {new_discounted_price:.2f}\n"
                            updated_lines.append(updated_line)
                            print("\nDiscount updated successfully.")
                            print("The Updated Price for This Item is: ", "RM",new_discounted_price)
                        except ValueError:
                            print("Invalid input. Please enter a number.")
                            return
                    else:
                        updated_lines.append(line)  # Keep the original line if not the selected item

            if not found:
                print("Item ID not found. Please try again.")
                return

            # Write the updated content back to the file
            with open("data/menu_items_with_discounts.txt", "w") as file:
                file.writelines(updated_lines)

        except FileNotFoundError:
            print("Error: menu_items_with_discounts.txt not found!")
            return

        # Ask if user wants to update another item
        again = input("Do you want to update another discount? (Y/N): ").lower()
        if again == "y":
            continue
        elif again == "n":
            break
        else:
            print("Invalid choice. Returning to menu.")
            break


def remove_discount():
    print("\n=== REMOVE DISCOUNT ===")
    item_id = input("Enter the Item ID to remove discount: ").strip()
    found = False
    updated_lines = []

    try:
        with open("data/menu_items_with_discounts.txt", "r") as file:
            for line in file:
                parts = [p.strip() for p in line.strip().split(",")]
                if parts[0] == item_id:
                    found = True
                    print(f"Discount removed for item: {parts[1]} ({parts[2]})")
                    price = parts[3]
                    updated_line = f"{parts[0]}, {parts[1]}, {parts[2]}, {price}, 0.0, {price}\n"
                    updated_lines.append(updated_line)
                else:
                    updated_lines.append(line)

        if not found:
            print("Item ID not found. No discount removed.")
            return

        with open("data/menu_items_with_discounts.txt", "w") as file:
            file.writelines(updated_lines)

    except FileNotFoundError:
        print("Error: menu_items_with_discounts.txt file not found!")



def modify_discount():
    print("\n=== MODIFY DISCOUNT ===")
    item_id = input("Enter the Item ID to modify discount: ").strip()
    found = False
    updated_lines = []

    try:
        with open("data/menu_items_with_discounts.txt", "r") as file:
            for line in file:
                parts = [p.strip() for p in line.strip().split(",")]
                if len(parts) != 6:
                    updated_lines.append(line)
                    continue

                if parts[0] == item_id:
                    found = True
                    name, size, price = parts[1], parts[2], float(parts[3])
                    current_discount = float(parts[4]) / price * 100
                    current_discounted_price = float(parts[5])

                    print(f"\nItem Found: {name} ({size})")
                    print(f"Current Discount: {current_discount:.2f}%")
                    print(f"Current Discounted Price: RM{current_discounted_price:.2f}")

                    print("\n1. Increase Discount ")
                    print("2. Decrease Discount ")
                    action = input("Select Option (1 or 2) ").strip()
                    if action not in ["1", "2"]:
                        print("Invalid choice. Please enter '1' or '2'.")
                        return

                    try:
                        change_amount = float(input("Enter the percentage to adjust (e.g., 5 for 5%): "))
                        if change_amount < 0:
                            print("Please enter a positive number.")
                            return

                        if action == "1":
                            new_discount = current_discount + change_amount
                        else:
                            new_discount = current_discount - change_amount

                        # Bound check
                        if not 0 <= new_discount <= 100:
                            print("Invalid new discount. New discount must be between 0% and 100%.")
                            return

                        new_discounted_price = price - (price * new_discount / 100)

                        updated_line = f"{item_id}, {name}, {size}, {price:.2f}, {(price * new_discount / 100):.2f}, {new_discounted_price:.2f}\n"
                        updated_lines.append(updated_line)

                        print(f"\n✅ Discount successfully {'increased' if action == "1" else 'decreased'} to {new_discount:.1f}%")
                        print(f"➡ New Discounted Price: RM{new_discounted_price:.2f}")

                    except ValueError:
                        print("Invalid input. Please enter a number.")
                        return
                else:
                    updated_lines.append(line)

        if not found:
            print("Item ID not found. No changes made.")
            return

        # Save updates
        with open("data/menu_items_with_discounts.txt", "w") as file:
            file.writelines(updated_lines)

    except FileNotFoundError:
        print("Error: menu_items_with_discounts.txt not found!")


def discountMenu():
    while True:
        print("\n=== DISCOUNT MANAGEMENT ===")
        print("1. Add Discount")
        print("2. Remove Discount")
        print("3. Modify Discount")
        print("4. View All Discounts")
        print("0. Back To Main Menu")
        discount_choice = input("\nChoose category (0-4): ").strip()

        if discount_choice == "1":
            add_discount()
        elif discount_choice == "2":
            remove_discount()
        elif discount_choice == "3":
            modify_discount()
        elif discount_choice == "4":
            discount()
        elif discount_choice == "0":
            break
