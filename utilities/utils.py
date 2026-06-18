from datetime import datetime

def compareDates(startDate, middleDate, endDate):
    """
    Check if a given date range is valid.

    Args:
        startDate (str): The start of the date range (in YYYY-MM-DD format)
        middleDate (str): A date within the date range (in YYYY-MM-DD format)
        endDate (str): The end of the date range (in YYYY-MM-DD format)

    Returns:
        True if the middleDate is between the start and end date of the date range, False otherwise.
    """
    if datetime.strptime(startDate, "%Y-%m-%d").date() <= datetime.strptime(middleDate, "%Y-%m-%d").date() <= datetime.strptime(endDate, "%Y-%m-%d").date():
        return True
    else:
        return False