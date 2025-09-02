month=input("Enter Month Name: ").strip().lower()
days_in_month={
    "january":31,
    "february":28,
    "march":31,
    "april":30,
    "may":31,
    "june":30,
    "july":31,
    "august":31,
    "september":30,
    "october":31,
    "november":30,
    "december":31
    }
if month in days_in_month:
    print(f"{month.capitalize()} has {days_in_month[month]} of days")
else:
    print("invalid month")
