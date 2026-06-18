from datetime import datetime
from datetime import date

def viewFeedback(startDate, endDate):
    """
    Display customer feedbacks within a specified date range.

    Args:
        startDate (str): Formatted as 'YYYY-MM-DD', the start of the date range.
        endDate (str): Formatted as 'YYYY-MM-DD', the end of the date range.
    """
    with open("data/feedback.txt", "r") as file:
        fileContent = file.read()
        lines = fileContent.splitlines()
        displayedFeedback = []
        # Initialize a variable for storing the feedbacks that are within the date range.
        for line in lines:
            feedbackDate = line.split("|")[-1]
            if (datetime.strptime(startDate, "%Y-%m-%d")
                    <= datetime.strptime(feedbackDate, "%Y-%m-%d")
                    <= datetime.strptime(endDate, "%Y-%m-%d")):
                displayedFeedback.append(line)
        print("\n".join(displayedFeedback) if displayedFeedback != [] else "No feedback is found within this date range.")

def createFeedback(foodName, foodSize, rating, review):
    """
    Create a feedback record in the feedback.txt file.

    Args:
        foodName (str): Name of the food to be reviewed.
        foodSize (str): Size of the food.
        rating (str): A rating number ranging from 1 to 5.
        review (str): Comment of the food.
    """
    with open("data/feedback.txt", "a") as file:
        file.write(f"{foodName}|{foodSize}|{rating}|{review}|{date.today()}\n")
