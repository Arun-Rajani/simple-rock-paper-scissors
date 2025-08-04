import random
import time
def game_again():
    play_again = input("Do you want to play again say y for yes n for no: ")
    if play_again == "y":
        game_decide()
    elif play_again == "n":
        quit()
    else:
        print("Please enter y or n for yes or no")
        game_again()
def game_decide():
    user_choice = input("Enter r for rock, p for paper and s for scissors and then press enter:")
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)
    print("Go")
    time.sleep(1)
    possible_choices = ["r", "p", "s"]
    computer_choice = random.choice(possible_choices)
    print(computer_choice)
    if user_choice == computer_choice:
        print("Draw")
    elif user_choice == "r" and computer_choice == "s":
        print("You Win")
    elif user_choice == "s" and computer_choice == "p":
        print("You Win")
    elif user_choice == "p" and computer_choice == "r":
        print("You Win")
    elif user_choice == "s" and computer_choice == "r":
        print("You Lose")
    elif user_choice == "p" and computer_choice == "s":
        print("You Lose")
    elif user_choice == "r" and computer_choice == "p":
        print("You Lose")   
    else:
        print("Please enter either of these three letters")
    game_again()
game_decide()