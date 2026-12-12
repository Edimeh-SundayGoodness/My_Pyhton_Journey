import random

print("ROCK, PAPER AND SCISSORS GAME")

choices = ["rock", "paper", "scissors"]
Computer_choice = random.choice(choices)
while True:
    user_choice = input("Enter your choice (rock, paper, scissors): \n").lower()
    print(f"Computer chose: {Computer_choice}")

    if user_choice == "rock" and Computer_choice == "scissors":
        print("You win! Rock beats scissors.")
    elif user_choice == "paper" and Computer_choice == "rock":
        print("You win! Paper beats rock.")
    elif user_choice == "scissors" and Computer_choice == "paper":
        print("You win! Scissors beats paper.")
    elif user_choice == Computer_choice:
        print("It's a tie!")
    else:
        print("Sorry, you lose!")

    while True:
        play_again = input("Do you want to play again? (yes/no): \n").lower()
        if play_again == "yes":
            break
        elif play_again == "no":
            print("Thanks for playing! Goodbye.")
            exit()
        else:
            ("Invalid choice, enter yes or no")