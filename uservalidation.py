password=input("Enter password: ")
upper=False
lower=False
digit=False
special=False
special_char="@!#$%&*()?"
for char in password:
    if char.isupper():
        upper=True
    elif char.islower():
        lower=True
    elif char.isdigit():
        digit=True
    elif char in special_char:
        special=True

if len(password)<6 or len(password)>8:
    print("Password length must be between 6 and 12 characters")
elif not upper:
    print("Password must contain at least one uppercase letter (A-Z)")
elif not lower:
    print("Password must contain at least one lowercase letter (a-z)")
elif not digit:
    print("Password must contain at least one digit (0-9)")
elif not special:
    print(f"Password must contain at least one special character{special_char}")
else:
    print("The given password is Valid")
        
