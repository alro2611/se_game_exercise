import random

def random_number_within_range(lowest_number, highest_number):
    return random.randint(lowest_number, highest_number)

user_choice = input("Rock, Paper, Scissors?")

computer_choice = random_number_within_range(1, 3)

if computer_choice == 1:
    computer_choice = "Rock"
elif computer_choice == 2:
    computer_choice = "Paper"
else:
    computer_choice = "Scissors"

print("Computer chose:", computer_choice)

# Game logic
if user_choice == computer_choice:
    print("It's a tie!")

elif user_choice == "Rock":
    if computer_choice == "Scissors":
        print("You win!")
    else:
        print("Computer wins!")

elif user_choice == "Paper":
    if computer_choice == "Rock":
        print("You win!")
    else:
        print("Computer wins!")

elif user_choice == "Scissors":
        if computer_choice == "Paper":
        print("You win!")
    else:
        print("Computer wins!")

# now adding while loop to allow user to play multiple times
import random

def random_number_within_range(lowest_number, highest_number):
    return random.randint(lowest_number, highest_number)
user_choice = input("Rock, Paper, Scissors?")
while True:
    computer_choice = random_number_within_range(1, 3)

    if computer_choice == 1:
        computer_choice = "Rock"
    elif computer_choice == 2:
        computer_choice = "Paper"
    else:
        computer_choice = "Scissors"

    print("Computer chose:", computer_choice)

    # Game logic
    if user_choice == computer_choice:
        print("It's a tie!")

    elif user_choice == "Rock":
        if computer_choice == "Scissors":
            print("You win!")
        else:
            print("Computer wins!")

    elif user_choice == "Paper":
        if computer_choice == "Rock":
            print("You win!")
        else:
            print("Computer wins!")

    elif user_choice == "Scissors":
            if computer_choice == "Paper":
            print("You win!")
        else:
            print("Computer wins!")

    play_again = input("Do you want to play again? (yes/no)")
    if play_again.lower() != "yes":
        break 
