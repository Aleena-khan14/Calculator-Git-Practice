from utils import add,subtract

print("Simple Calculator")
print("1. Addition")
print("2. Subtraction")

choice = input("Choose operation: ")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if choice == "1":
    print("Result:", add(num1, num2))
elif choice == "2":
    print("Result:", subtract(num1, num2))
else:
    print("Invalid choice")
