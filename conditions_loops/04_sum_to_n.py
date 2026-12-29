# Program 4: Calculate the sum from 1 to a given number

n = int(input("Enter a positive integer: "))
total = 0

for i in range(1, n + 1):
    total += i

print(f"Sum of numbers from 1 to {n}: {total}")
