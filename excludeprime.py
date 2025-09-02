start=int(input("Enter a starting number: "))
end=int(input("Enter a stopping number: "))
print(f"Numbers between {start} and {end} (excepting primes):")
for num in range(start,end+1):
    if num>1:
        is_prime=True
        for i in range(2,num):
            if num%i==0:
                is_prime=False
                break
        if not is_prime:
                print(num,end=" ")
    else:
        print(num,end=" ")
       
