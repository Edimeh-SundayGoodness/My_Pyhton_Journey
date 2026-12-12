import random

print("Welcome to the Number Guessing Game!")

secret_number = random.randint(1, 100)
user_guess = None

while user_guess != secret_number:
    user_guess = int(input("Guess a number between 1 and 100\n"))
    if user_guess < secret_number:
        print("Your guess is too low. Try again!")
    elif user_guess > secret_number:
        print("Your guess is too high. Try again!")
    else:
        print("Congratulations! You guessed the number!")

    while user_guess == secret_number:
        choice = input("Do you want to play again? (yes/no)\n")

        if choice.lower() == "yes":
            secret_number = random.randint(1, 100)
            user_guess = None
            break
        elif choice.lower() == "no":
            print("Thank you for playing the Number Guessing Game!")
            exit()
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")