print("Welcome to my GPA Calculator")

number_of_courses = int(input("How many courses are you offering\n"))

total_weighted_points = 0
total_credit_unit = 0

for course in range(number_of_courses):
    course_name = input("Enter course name:\n")
    score = float(input("Enter your score:\n"))
    credit_unit = int(input("Enter course credit unit:\n"))

    if score >= 70:
        grade = "A"
        grade_point = 5
    elif score <= 69 and score >= 60:
        grade = "B"
        grade_point = 4
    elif score <= 59 and score >= 50:
        grade = "C"
        grade_point = 3
    elif score <= 49 and score >= 40:
        grade = "D"
        grade_point = 2
    else:
        grade = "F"
        grade_point = 0

    weighted_points = grade_point * credit_unit

    total_weighted_points = total_weighted_points + weighted_points
    total_credit_unit = total_credit_unit + credit_unit

    print(f"Course: {course_name}")
    print(f"Grade: {grade}")
    print(f"Grade Point: {grade_point}")

if total_credit_unit > 0:
    gpa = total_weighted_points / total_credit_unit
    print(f"Your GPA is: {gpa}")
else:
    print("Invalid credit unit, cannot calculate GPA")
