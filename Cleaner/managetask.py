def manage_task():
    print("\n========== TASK MANAGEMENT ==========")
    print("1. Mark Completed Task")
    print("2. Add New Task")
    print("0. Exit To Main Menu")
    task_choice = input("Please Select An Option (0-2) ").strip().lower()
    if task_choice == "1":
        marktasks()
    elif task_choice == "2":
        newtasks()
    elif task_choice == "0":
        from Cleaner.cleaner_main import cleaner__main_page
        cleaner__main_page(cleaner_id=None)
    else:
        print("Invalid Input, Please Enter 0 to 2")
        manage_task()

def marktasks():
    try:
        with open ("Cleaner/task.txt","r") as task_file:
            tasks = task_file.readlines()
        completed = input("Please Enter The Task ID that has been Completed ").strip().capitalize()

        matched_task = None
        for task in tasks:
            if task.startswith(completed + ":"):
                matched_task = task.strip()  # Remove newline
                break

        if matched_task:
            updated_tasks = [task for task in tasks if not task.startswith(completed + ":")]
            with open("Cleaner/task.txt", "w") as task_file:
                task_file.writelines(updated_tasks)
            task_desc = matched_task.split(":", 1)[1].strip()
            print(f"Task {completed} ({task_desc}) is marked as completed and removed. ")
            manage_task()
        else:
            print("Task ID not found. Please check and try again.")
            marktasks()

    except FileNotFoundError:
        print("task.txt File Not Found")



def newtasks():
    try:
        with open ("Cleaner/task.txt","r") as task_file:
            tasks = task_file.readlines()
            if tasks:
                last_task = tasks[-1].strip()  # Get last line
                last_id = last_task.split(":")[0]  # e.g., 'T05'
                last_num = int(last_id[1:])  # Extract number: 5
                next_id = f"T{last_num + 1:02d}"  # Format: T06
            else:
                next_id = "T01"  # If file is empty
        new_task_name = input("Please Enter A New Task ").strip().capitalize()
        new_task = f"{next_id}: {new_task_name}\n"

        with open("Cleaner/task.txt", "a") as task_file:
            task_file.write(new_task)
        print(f"New task added: {new_task.strip()}\n")
        manage_task()

    except FileNotFoundError:
        print("task.txt File Not Found")





