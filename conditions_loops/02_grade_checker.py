# Program 2: Convert a mark to a grade

mark = int(input("Enter a mark from 0 to 100: "))

if 90 <= mark <= 100:
    grade = "A"
elif 80 <= mark < 90:
    grade = "B"
elif 70 <= mark < 80:
    grade = "C"
elif 60 <= mark < 70:
    grade = "D"
elif 0 <= mark < 60:
    grade = "F"
else:
    grade = "Invalid mark"

print("Grade:", grade)
