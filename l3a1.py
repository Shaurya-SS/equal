def check(n1,n2):
    if((n1 ^ n2) !=0):
        print("Number are not equal")
    else:
        print("Both number are equal")

n1 = int(input("Enter first number to compare : "))
n2 = int(input("Enter second number to compare : "))

check(n1,n2)
