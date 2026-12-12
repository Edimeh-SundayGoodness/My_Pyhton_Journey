print("MY MULTIPLICATION CALCULATOR")

while True:
    number_input = int(input("Enter a number and I will give you the multiplication table\n"))
    question = int(input("Where do you want to table to stop?\n"))

    for number in range(1, question + 1):
        result = number_input * number
        print(f"{number_input} x {number} = {result}")


    while True:
        choice = input("Do you want to generate another table? (yes/no)\n")
        if choice.lower() == "yes":
            break
        elif choice.lower() == "no":
            print("Thank you for using my multiplication calculator")
            exit()
        else:
            print("Invalid input, enter yes or no")