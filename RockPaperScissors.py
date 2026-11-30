# Rock-Paper-Scissors game using numbered choices and input validation.
import random

CHOICES = {1: "Rock", 2: "Paper", 3: "Scissors"}
# Only these three player/computer pairs count as a player win.
WINNING_CHOICES = {(1, 3), (2, 1), (3, 2)}


# Display the numbered choices and the game rules.
print("Welcome to Rock Paper Scissors Game")
print("Rules")
print("1. Rock vs Paper -> Paper wins")
print("2. Paper vs Scissors -> Scissors wins")
print("3. Scissors vs Rock -> Rock wins")

while True:
    try:
        # int() converts the player's text input into a number.
        user_choice = int(input("1. Rock\n2. Paper\n3. Scissors\nEnter Your Choice: "))
        # Reject numbers that do not correspond to a game choice.
        if user_choice not in CHOICES:
            print("Please enter a number between 1 and 3.")
            continue
    except ValueError:
        # This runs when the entered text is not a valid integer.
        print("Please enter a valid number between 1 and 3.")
        continue

    # randint generates one random choice from the three options.
    computer_choice = random.randint(1, 3)
    print("Your Choice:", CHOICES[user_choice])
    print("Computer Choice:", CHOICES[computer_choice])

    if user_choice == computer_choice:
        print("Tie")
    elif (user_choice, computer_choice) in WINNING_CHOICES:
        print("User Wins")
    else:
        print("Computer Wins")

    while True:
        play_again = input("Do you want to play again? [Y/N]: ").strip().lower()
        if play_again in ("y", "n"):
            break
        print("Please enter Y or N.")

    if play_again == "n":
        break
