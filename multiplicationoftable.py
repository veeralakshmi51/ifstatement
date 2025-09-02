number=int(input("Enter a number: "))
print("multiplication table for: ",number)
for i in range(1,11):
    print(str(i)+"*"+str(number)+"="+str(i*number))
    #print(f"{i}*{number}={i*number}")
