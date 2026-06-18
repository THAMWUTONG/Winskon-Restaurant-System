def feedback_main():
    print("\n=========== FeedBack Page ============")
    print("HI Welcome to Feedback Page!")
    try:
        with open ("Cleaner/feedback.txt","a") as feedback_file:
            user = input("Please Enter Your Cleaner ID ")
            feedback = input("Please Enter Your Cleaner's Feedback ")

            feedback_file.write(f"CleanerID: {user}\n")
            feedback_file.write(f"Feedback: {feedback}\n\n")
            feedback_file.flush()

            print("Thank You! Your Feedback Has Been Recorded")
            from Cleaner.cleaner_main import cleaner__main_page
            cleaner__main_page(cleaner_id=None)

    except FileNotFoundError:
        print("feedback.txt not found")
        from Cleaner.cleaner_main import cleaner__main_page
        cleaner__main_page(cleaner_id=None)

