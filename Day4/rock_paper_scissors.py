import random

print("ROCK, PAPER AND SCISSORS GAME")

choices = ["rock", "paper", "scissors"]
Computer_choice = random.choice(choices)

user_win = 0
computer_win = 0
draw = 0
while True:
    user_choice = input("Enter your choice (rock, paper, scissors): \n").lower()
    print(f"Computer chose: {Computer_choice}")

    if user_choice == "rock" and Computer_choice == "scissors":
        print("You win! Rock beats scissors.")
        user_win += 1
    elif user_choice == "paper" and Computer_choice == "rock":
        print("You win! Paper beats rock.")
        user_win += 1
    elif user_choice == "scissors" and Computer_choice == "paper":
        print("You win! Scissors beats paper.")
        user_win += 1
    elif user_choice == Computer_choice:
        print("It's a tie!")
        draw += 1
    else:
        print("Sorry, you lose!")
        computer_win += 1

    while True:
        play_again = input("Do you want to play again? (yes/no): \n").lower()
        if play_again == "yes":
            break
        elif play_again == "no":
            print(f"Result: User wins:{user_win}, Computer wins:{computer_win}, Draw:{draw}")
            if user_win > computer_win:
                print("You are the winner")
            elif user_win < computer_win:
                print("Computer is the winner")
            else:
                print("It's a draw")
            print("Thanks for playing! Goodbye.")
            exit()
        else:
            print("Invalid choice, enter yes or no")