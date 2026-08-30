a = int(input("Enter a number a: "))
b = int(input("Enter a number b: "))
c = int(input("Enter a number c: "))
if (a > b) and (a > c):
    print(a, "is the largest number.")
elif (b > a) and (b > c):
    print(b, "is the largest number.")
elif (c > a) and (c > b):
    print(c, "is the largest number.")  
else:
    print("All numbers are equal.")