startNumber=int(input("Enter starting number"))
stopNumber=int(input("Enter stop number"))
print("The entered number is : ", startNumber)
print("The entered stop number is : ",stopNumber)
sum=0
for i in range(startNumber,stopNumber):
    if(i%2!=0):
        sum=sum+i
print("The sum of odd number: ",sum)

