# ROCK PAPER SCISSORS 
import random
user_choice = int(input("What do you choose ? Type '0' for Rock, '1' for Paper and '2' for Scissors : "))
computer_choice = random.randint(0,2) 
print(f"Computer chose {computer_choice}")
if user_choice >=3 or user_choice < 0 :
    print("You typed an invalid number. YOU LOSE!")
elif user_choice == 0 or computer_choice == 2 :
    print("YOU WIN!")
elif computer_choice == 0 or user_choice == 2 :
    print("YOU LOSE!")
elif computer_choice > user_choice :
    print("YOU LOSE!")
elif user_choice > computer_choice :
    print("YOU WIN!")
elif computer_choice == user_choice :
    print("It's a DRAW!")
