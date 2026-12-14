import random

print("Welcome to my Password Generator")

uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
letters = "abcdefghijklmnopqrstuvwxyz"
special_characer = "!£$%^&*@#?"
numbers = "0123456789"

all_characters = letters + special_characer + numbers + uppercase_letters

while True:
    password_selector = ""
    while True:
        try:
            user_input = int(input("How long do you want the password to be\n"))

            if user_input < 0:
                print("Enter a number greater than zero")
            else:
                break

        except ValueError:
            print("Invalid input, enter a valid number")
            continue

    for password in range(user_input):
        selected_character = random.choice(all_characters)
        password_selector = password_selector + selected_character

    print(password_selector)

    while True:
        choice = input("Do you want to create another password (yes/no)\n")
        if choice.lower() == "yes":
            break
        elif choice.lower() == "no":
            print("Thank you for using my password generator")
            exit()
        else:
            print("Invalid input, please enter yes or no")
        