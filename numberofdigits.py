value=input("Enter a string: ")
print("The entered value is :" ,value)
letterCount=0
digitCount=0
for ch in value:
    if ch.isalpha():
        letterCount=letterCount+1
    elif ch.isdigit():
        digitCount=digitCount+1

print("Total letters: ",letterCount)
print("Total Digits: ",digitCount)
