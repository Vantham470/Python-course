# choice game
import random
options = ("rock", "paper", "scissors")

running = True


while running:

    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice (rock, paper, scissors): ").lower()

    print(f"Player: {player}")
    print(f"Computer: {computer}")


    if player == computer:
        print("It's a tie!")
    elif player == "rock" and computer == "scissors":
        print("You won!")
    elif player == "paper" and computer == "rock":
        print("You won!")
    elif player == "scissors" and computer == "paper":
        print("You won!")
    else:
        print("You lose!")

    # play_again = input("Play again? (y/n): ").lower() 
    # if not play_again == "y": # use not if the player don't want to play again
        # running = False
    # Or we can use 
    if not input("Play again? (y/n): ").lower() == "y":
        running = False


    print("Thanks for playing!")
