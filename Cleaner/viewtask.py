def viewtask():
    print ("\n=========== Daily Tasks ============")
    try:
        with open ("Cleaner/task.txt","r") as taskfile:
            print(taskfile.read())
    except FileNotFoundError:
        print("task.txt not found")
    exit = input("Press 0 to Return to Main Page ").strip().lower()
    if exit == "0":
        from Cleaner.cleaner_main import cleaner__main_page
        cleaner__main_page(cleaner_id=None)
    else:
        print("Invalid Choice, Please Re-Enter")
        viewtask()


