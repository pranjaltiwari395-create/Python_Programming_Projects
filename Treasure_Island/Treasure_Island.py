# Treasure Island
print("Welcome to Treasure Island.\nYour mission is to find the Treasure.")
choice_1=input("You're at a crossroad, where do you want to go ? Type 'left' or 'right' ").lower()
if choice_1 == 'left':
    choice_2 = input("You've come to a lake. There is an Island in the middle of the lake. Type 'wait' to wait for a boat. Type 'swim' to swim across. ").lower()
    if choice_2 == 'wait':
        choice_3 = input("You arrived at the island unharmed. There is house with 3 doors. One Red, One Yellow and One Blue. Which colour do you choose ? ").lower()
        if choice_3 == 'red':
            print("It's a room full of fire. GAME OVER!")
        elif choice_3 == 'yellow':
            print("Congratulations! You found the Treasure. YOU WIN!")
        elif choice_3 == 'blue':
            print("You enter a room of beasts. GAME OVER!")
        else :
            print("You chose a door that doesn't exist. GAME OVER!")
    else :
        print("You got attacked by an angry trout. GAME OVER!")
else:
    print("You fell into a hole. GAME OVER!")
