num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")
if num<0:
    print(num, "is Negative")
if num>0:
    print(num, "is Positive")
if num==0:
    print(num, "is zero")
   
if 1 <= num <= 100:
    print("Number is between 1 and 100")
else:
    print("Number is not in range")

print("Multiple of 5?", num % 5 == 0)   