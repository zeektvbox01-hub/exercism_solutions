"""Finds leap years"""

def leap_year(year: int) -> bool:
    """Check if a given year is a leap year.
 
    Parameters:
        year: The year to be tested
 
    Returns:
        Is the year a leap year?
    """
    return not year % 4 and (bool(year % 100) or not year % 400)
    