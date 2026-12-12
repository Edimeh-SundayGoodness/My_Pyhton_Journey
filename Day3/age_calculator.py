from datetime import datetime

print("Welcome to my Age Calculator!")

while True:
    user_input = input("Please enter your birth year: \n")

    birth_year = int(user_input)
    current_year = datetime.now().year

    age = current_year - birth_year

    print(f"You are {age} years old!")

    choice = input("Do you want to calculate another age? (yes/no): \n")
    if choice.lower() != "yes":
        break
    