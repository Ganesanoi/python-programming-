ch = input("Enter a character: ")

if len(ch) != 1:
    print("Invalid Input")
elif ch in "AEIOUaeiou":
    print("Vowel")
elif ch.isalpha():
    print("Consonant")
else:
    print("Invalid Input")