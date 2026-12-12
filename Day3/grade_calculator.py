print("STUDENT GRADE CALCULATOR")
print("Welcome to my Grade Calculator!")

while True:
    score = float(input("Please enter your examination score: \n"))
     
    if score >= 70:
        print("You got an A")
        print("Congratulations! You have passed the examination.")
    elif score <= 69 and score >= 60:
        print("You got a B")
        print("Congratulations! You have passed the examination.")
    elif score <= 59 and score >= 50:
        print("You got a C")
        print("You have passed the examination.")
    elif score <= 49 and score >= 40:
        print("You got a D")
        print("You have not passed the examination.")
    else:
        print("You got an F")
        print("You have failed the examination.")

    while True:
        choice = input("Do you want to calculate another grade? (yes/no): \n")
        
        if choice.lower() == "yes":
            break
        elif choice.lower() == "no":
            print("Thank you for using my Grade Calculator!")
            exit()
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
    
    