user_input=input("Enter a string or number: ")
print("The user input is: ",user_input)
palindrome=user_input.replace(" ","").lower()
if palindrome==palindrome[::-1]:
    print(f"{user_input} is a palindrome")
else:
    print("Not a palindrome")
