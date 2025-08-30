import random

rock = 1
paper = 2
scissors = 3

while True:
    user_choice = int(input("Enter your choice (1 - Rock, 2 - Paper, 3 - Scissors \): "))
    computer_choice = random.randint(1, 3)

    if user_choice == rock and computer_choice == scissors:
        print("Rock beats scissors. You win!")
    elif user_choice == paper and computer_choice == rock:
        print("Paper beats rock. You win!")
    elif user_choice == scissors and computer_choice == paper:
        print("Scissors beat paper. You win!")
    elif user_choice == computer_choice:
        print("Its a tie!")
    else:
        print("You lose! Try again.")

    print("Do you want to play again (y/n)? = ")
    ans = input().lower()
    if ans == 'n':
        break
