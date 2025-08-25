# Check if a year is a leap year

def is_leap_year(year):
    # A year is leap if divisible by 4 but not by 100,
    # except if divisible by 400
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    else:
        return False

# Example
year = int(input("Enter a year: "))
if is_leap_year(year):
    print(year, "is a Leap Year.")
else:
    print(year, "is NOT a Leap Year.")
