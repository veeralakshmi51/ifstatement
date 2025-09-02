num=int(input("Enter Number: "))
fact=1
if num<0:
    print("Factorial does not exist for negative number")
elif num==0:
    print("The factorial of 0 is 1")
else:
    for i in range(1,num+1):
        fact=fact*i

print(f"The factorial of {num} is: {fact}")
