from PyQt6.QtWidgets import *
from gui import *

# TODO: check name, validation for attempts [1,4], validation of score [0, 100], create csv row
# TODO: statistical analysis, see students, gradebook

num_students = int(input("Total number of students: "))

scores = input(f"Enter {num_students} score(s): ").split()
scores = [int(num) for num in scores if num.isnumeric()] # Remove non numbers
scores = [num for num in scores[:num_students]]
while len(scores) < num_students:
    scores = input(f"Enter {num_students} score(s): ").split()
    scores = [int(num) for num in scores if num.isnumeric()]
    scores = [num for num in scores[:num_students]]
best = max(scores)

for i, score in enumerate(scores):
    if score >= best - 10:
        grade = "A"
    elif score >= best - 20:
        grade = "B"
    elif score >= best - 30:
        grade = "C"
    elif score >= best - 40:
        grade = "D"
    else:
        grade = "F"

    print(f"Student {i + 1} score is {score} and grade is {grade}")