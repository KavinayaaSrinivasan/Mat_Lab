# Program 5: Allow a limited number of password attempts

password = "python123"
attempts = 3

while attempts > 0:
    guess = input("Enter password: ")
    if guess == password:
        print("Access granted")
        break

    attempts -= 1
    if attempts > 0:
        print(f"Wrong password. {attempts} attempt(s) remaining.")
    else:
        print("Access denied")
