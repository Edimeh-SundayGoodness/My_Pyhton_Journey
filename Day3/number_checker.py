print("Welcome to my Number Checker!")

while True:
    number_input = input("Enter a number to check if it is even or odd\n")
    number = int(number_input)

    if number % 2 == 0:
        print(f"{number} is an even number")
    else:
        print(f"{number} is an odd number")

    while True:
        choice = input("Do you want to check another number (yes/no)\n")

        if choice.lower() == "yes":
            break
        elif choice.lower() == "no":
            print("Thank you for using my Number Checker!")
            exit()
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
