# Program 3: Perform basic arithmetic

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))

print(f"Sum: {first + second}")
print(f"Difference: {first - second}")
print(f"Product: {first * second}")
print(f"Quotient: {first / second if second != 0 else 'Undefined (division by zero)'}")
