# ====================
# WELCOME BANNER
# ====================
def print_welcome():
    print("\n"+"="*50)
    print(" "*15 + "Welcome to Restaurant")
    print("="*50 + "\n")

def chef_entry():
    while True:
        print("\n--- CHEF MENU ---")
        print("1. Manage Recipes")
        print("2. Check Inventory")
        print("3. Report Equipment Issue")
        print("0. Exit")
        choice = input ("Enter your choice (0-3): ")

        if choice =="1":
            manage_recipes()
        elif choice =="2":
            check_inventory()
        elif choice =="3":
            report_equipment()
        elif choice =="0":
            break
        else:
            print("Invalid choice. Try again.")


def manage_recipes():
    while True:
        print("\n=== RECIPE MANAGEMENT ===")
        print("1. Add New Recipe")
        print("2. Update Recipe")
        print("3. Delete Recipe")
        print("4. View All Recipes")
        print("5. Return to Main Menu")

        choice = input("Enter your choice (1-5): ")

        if choice =="1":
            add_recipe()
        elif choice =="2":
            update_recipe()
        elif choice =="3":
            delete_recipe()
        elif choice =="4":
            view_recipes()
        elif choice =="5":
            break
        else:
            print("Invalid input. Please enter 1-5.")

def add_recipe():
    print("\n--- ADD NEW RECIPE ---")

    #Input validation
    while True:
        name = input("Recipe name: ").strip()
        if name:
            break
        print("Error: Recipe name cannot be empty!")

    #Generate unique ID
    try:
        with open("Chef/recipes.txt","r")as f:
            last_id = max(int(line.split(",")[0][1:])for line in f)if f.read(1) else 0
    except FileNotFoundError:
        last_id = 0
    new_id = f"R{last_id + 1:03d}"

    #Get ingredients and steps
    ingredients = []
    while True:
        ing = input("Add ingredient (format: name:quantity) or 'done' to finish: ")
        if ing.lower() == 'done':
            if not ingredients:
                print("Error: At least one ingredient required! ")
                continue
            break
        if ":" not in ing:
            print(":Error: Use ':' to separate name and quantity!")
            continue
        ingredients.append(ing)

    steps = []
    while True:
        step = input("Add cooking step or 'done' to finish: ")
        if step.lower() == 'done':
            if not steps:
                print("Error: At least one step required!")
                continue
            break
        steps.append(step)

    # Save to file
    with open("Chef/recipes.txt", "a") as f:
        f.write(f"{new_id},{name},{'|'.join(ingredients)},{'|'.join(steps)}\n")
    print(f"\nRecipe '{name}' added successfully (ID: {new_id})")

def update_recipe():
    print("\n--- UPDATE RECIPE ---")
    recipes = load_recipes()

    if not recipes:
        print("No recipes found!")
        return

    # Display available recipes
    print("\nAvailable Recipes:")
    for i, (r_id, name, _, _) in enumerate(recipes, 1):
        print(f"{i}. {name} ({r_id})")

    # Select recipe to update
    while True:
        try:
            choice = int(input("\nEnter recipe number to update (0 to cancel): "))
            if choice == 0:
                return
            if 1 <= choice <= len(recipes):
                selected = recipes[choice-1]
                break
            print("Invalid selection! Please enter a number from the list.")
        except ValueError:
            print("Invalid input! Please enter a number.")

    r_id, old_name, old_ing, old_steps = selected

    # Get updates
    print(f"\nUpdating {old_name} ({r_id})")
    new_name = input(f"New name [{old_name}]: ").strip() or old_name

    print("\nCurrent ingredients:")
    for i, ing in enumerate(old_ing.split("|"), 1):
        print(f"{i}. {ing}")

    # Simplified update - in practice you might want more granular control
    new_ing = input("\nEnter all new ingredients (format: name:qty|name:qty): ").strip() or old_ing

    print("\nCurrent steps:")
    for i, step in enumerate(old_steps.split("|"), 1):
        print(f"{i}. {step}")

    new_steps = input("\nEnter all new steps (separated by '|'): ").strip() or old_steps

    #Update in memory
    recipes = (r_id, new_name, new_ing, new_steps)
    # Save all recipes back to file
    with open("Chef/recipes.txt", "r") as f:
        lines = f.readlines()
    with open("Chef/recipes.txt", "w") as f:
        for l in lines:
            if l.startswith(recipes[0]):
                f.write(f"{recipes[0]},{recipes[1]},{recipes[2]},{recipes[3]}\n")
            else:
                f.write(l)
    print("\nRecipe updated successfully!")

def delete_recipe():
    print("\n--- DELETE RECIPE ---")
    recipes = load_recipes()

    if not recipes:
        print("No recipes found!")
        return

    print("\n'Available Recipes:")
    for i, (r_id, name, _, _) in enumerate(recipes, 1):
        print(f"{i}. {name} ({r_id}")

    while True:
        try:
            choice = int(input("\nEnter recipe number to delete (0 to cancel): "))
            if choice == 0:
                return
            selected = recipes[choice-1]
            break
        except (ValueError, IndexError):
            print("Invalid selection!")

    # Confirmation
    confirm = input(f"Are you sure you want to delete '{selected[1]}'? (y/n): ").lower()
    if confirm == 'y':
        del recipes[choice-1]
        with open("Chef/recipes.txt", "w") as f:
            for r in recipes:
                f.write(f"{r[0]},{r[1]},{r[2]},{r[3]}\n")
        print("Recipe deleted successfully!")
    else:
        print("Deletion cancelled.")

def view_recipes():
    try:
        with open("Chef/recipes.txt", "r") as f:
            recipes = [line.strip().split(",", 3) for line in f]
    except FileNotFoundError:
        print("No recipes found!")
        return

    print("\n=== ALL RECIPES ===")
    for r_id, name, ingredients, steps in recipes:
        print(f"\nID: {r_id}")
        print(f"Name: {name}")
        print("\nIngredients:")
        for ing in ingredients.split("|"):
            print(f"- {ing}")
        print("\nSteps:")
        for i, step in enumerate(steps.split("|"), 1):
            print(f"{i}, {step}")
        print("-" * 30)

def load_recipes():
    try:
        with open("Chef/recipes.txt","r") as f:
            return [line.strip().split(",", 3) for line in f]
    except FileNotFoundError:
        return []

def check_inventory():
    while True:
        print("\n===INVENTORY CHECK===")
        print("1. View All Inventory")
        print("2. Check Specific Ingredient")
        print("3. Check Recipe Requirements")
        print("0. Return to Chef Menu")

        choice = input("Enter your choice (0-3): ")

        if choice =="1":
            view_full_inventory()
        elif choice =="2":
            check_specific_ingredient()
        elif choice =="3":
            check_recipe_requirements()
        elif choice =="0":
            break
        else:
            print("Invalid input. Please enter 0-3.")

def view_full_inventory():
    try:
        with open("data/inventory.txt","r") as f:
            print("\n--- CURRENT INVENTORY ---")
            print("{:<20} {:<10} {:<10}".format("Ingredient", "Quantity", "Unit"))
            print("-" * 40)
            for line in f:
                _, name, qty, unit = line.strip().split(",")
                print("{:<20} {:<10} {:<10}".format(name, qty, unit))
    except FileNotFoundError:
        print("Inventory file not found! Contact manager.")

def check_specific_ingredient():
    ingredient = input("\nEnter ingredient name to check: ").strip().lower()

    try:
        with open("data/inventory.txt", "r") as f:
            found = False
            for line in f:
                _, name, qty, unit = line.strip().split(",")
                if name.lower() == ingredient:
                    print(f"\n{name}: {qty} {unit} available")
                    found = True
                    break
            if not found:
                print(f"Ingredient '{ingredient}' not found in inventory")
    except FileNotFoundError:
        print("Inventory file not found! Contact manager.")

def check_recipe_requirements():
    recipes = load_recipes()
    if not recipes:
        print("No recipes found!")
        return
    # Show recipe list
    print("\nAvailable Recipes:")
    for i, (r_id, name, _, _)in enumerate(recipes, 1):
        print(f"{i}. {name} ({r_id})")

    # Select recipe
    try:
        choice = int(input("\nSelect recipe to check (0 to cancel): "))
        if choice == 0:
            return
        selected = recipes[choice-1]
    except (ValueError, IndexError):
        print("Invalid selection!")
        return
    # Load inventory
    try:
        with open("data/inventory.txt","r") as f:
            inventory = {line.split(",")[1].lower(): line.strip().split(",")[2:] for line in f}
    except FileNotFoundError:
         print("Inventory file not found! Contact manager.")
         return
    # Check each ingredient
    missing = []
    low_stock = []
    r_id, r_name, ingredients, _= selected

    print(f"\nChecking ingredients for {r_name}:")
    for ing_pair in ingredients.split("|"):
        ing_name, ing_req = ing_pair.split(":")
        ing_name = ing_name.strip().lower()
        ing_req_num = "".join([l for l in ing_req if l.isdigit()])

        if ing_name not in inventory:
            missing.append(f"{ing_name} (required: {ing_req})")
            continue

        avail_qty, unit = inventory[ing_name]
        if float(avail_qty) < float(ing_req_num):
            low_stock.append(f"{ing_name} (available: {avail_qty}{unit}, needed:{ing_req})")

    # Display results
    if not missing and not low_stock:
        print("All ingredients are sufficiently stocked!")
    else:
        if missing:
            print("\nMISSING INGREDIENTS:")
            for item in missing:
                print(f"- {item}")
        if low_stock:
            print("\nLOW STOCK:")
            for item in low_stock:
                print(f"- {item}")

def report_equipment():
    while True:
        print("\n===EQUIPMENT REPORT MENU===")
        print("1. View All Equipment")
        print("2. Check Specific Equipment")
        print("3. Check Maintenance Status")
        print("0. Return to Main Menu")

        choice = input("Enter your choice (0-3): ")

        if choice == "1":
            view_all_equipment()
        elif choice == "2":
            check_specific_equipment()
        elif choice == "3":
            check_maintenance_status()
        elif choice =="4":
            break
        else:
            print("Invalid input. Please enter 0-3.")

def view_all_equipment():
    try:
        with open("Chef/equipment.txt","r") as f:
            print("\n--- CURRENT EQUIPMENT INVENTORY ---")
            print("{:<15} {:<20} {:<15}".format("ID", "Name", "Status", "Last Maintenance"))
            print("-" * 65)
            for line in f:
                eq_id, name, status, last_maintenance, _ = line.strip().split(",")
                print("{:<15} {:<20} {:<15} {:<15}".format(eq_id, name, status, last_maintenance))
    except FileNotFoundError:
        print("Equipment file not found! Contact administrator.")

def check_specific_equipment():
    equipment_name = input("\nEnter equipment name or ID to check: ").strip().lower()

    try:
        with open("Chef/equipment.txt", "r") as f:
            found = False
            for line in f:
                eq_id, name, status, last_maintenance, _ = line.strip().split(",")
                if equipment_name in name.lower() or equipment_name == eq_id.lower():
                    print(f"\nEquipment Details:")
                    print(f"ID: {eq_id}")
                    print(f"Name: {name}")
                    print(f"Status: {status}")
                    print(f"Last Maintenance: {last_maintenance}")
                    found = True
                    break
            if not found:
                 print(f"Equipment '{equipment_name}' not found in inventory")
    except FileNotFoundError:
        print("Equipment file not found! Contact administrator.")

def check_maintenance_status():
    try:
        with open("Chef/equipment.txt", "r") as f:
            due_for_maintenance = []
            maintenance_required = []

            for line in f:
                eq_id, name, status, last_maintenance, _ = line.strip().split(",")

                if status.lower() == "maintenance required":
                    maintenance_required.append(f"{name} ({eq_id})")
                elif status.lower() == "operational":
                    due_for_maintenance.append(f"{name} ({eq_id}) - Last maintained: {last_maintenance}")

            if maintenance_required or due_for_maintenance:
                print("\n--- MAINTENANCE REPORT ---")
                if maintenance_required:
                    print("\nEQUIPMENT REQUIRING MAINTENANCE:")
                    for item in maintenance_required:
                        print(f"- {item}")

                if due_for_maintenance:
                    print("\nEQUIPMENT DUE FOR MAINTENANCE:")
                    for item in due_for_maintenance:
                        print(f"- {item}")
            else:
                print("\nAll equipment is in good condition with no maintenance required.")

    except FileNotFoundError:
        print("Equipment file not found! Contact administrator.")

def load_equipment():
    """Helper function to load equipment data (similar to your load_recipes function)"""
    try:
        with open("Chef/equipment.txt", "r") as f:
            return [line.strip().split(",") for line in f]
    except FileNotFoundError:
        return []

def exit_system():
    print("\n=== EXIT MENU ===")
    confirm = input("Are you sure you want to exit?(y/n): ").lower()

    if confirm == 'y':
        print("\nThank you for using the Restaurant Management System!")
        print("Saving data...")

        #Add any cleanup operations here if needed
        #Example:
        #save_all_data() #If you have a function to finalize data saving

        print("Goodbye!\n")
        return True # Signal to exit the program
    else:
        print("Returning to main menu...")
        return False







