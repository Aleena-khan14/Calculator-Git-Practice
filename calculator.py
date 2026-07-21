from utils import add,subtract,multiply,divide,modulus,power

print("Simple Calculator")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. EXponent")

choice = input("Choose operation: ")

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
except ValueError:
     print("Invalid input! Please enter numeric values.")
     exit()
if choice == "1":
    print("Result:", add(num1, num2))
elif choice == "2":
    print("Result:", subtract(num1, num2))
elif choice == "3":
    print("Result:", multiply(num1, num2))
elif choice == "4":
    print("Result:", divide(num1, num2))
elif choice == "5":
    print("Result:", modulus(num1, num2))
elif choice == "6":
    print("Result:", power(num1, num2))
else:
    print("Invalid choice")
