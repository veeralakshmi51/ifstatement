number=int(input("Enter a number: "))
print("The entered number is : " ,number)
order=len(str(number))
print("the number of digit in the given number " ,order)
sum=0
for digit in str(number):
    sum=sum+int(digit)**order
if number==sum:
    print(f"{number} is an Amstrong number")
else:
    print(f"{number} is not an Amstrong number")
    
