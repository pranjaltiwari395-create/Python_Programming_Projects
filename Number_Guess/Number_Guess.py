# Number guess
from random import randint
easy_level_turns = 10
hard_level_turns = 5
def check_answer(user_guess, actual_answer, turns):
    """Check the user's guess against the actual answer."""
    if user_guess > actual_answer:
        print("Too High.")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too Low.")
        return turns - 1
    else:
        print(f"You got it! The answer was {actual_answer}")
        return turns
def set_difficulty():
    """Set the game difficulty based on user input."""
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if level == "easy":
        return easy_level_turns
    else:
        return hard_level_turns
def game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    answer = randint(1, 100)
    print(f"Pssst, the correct answer is {answer}")  
    turns = set_difficulty()
    guess = 0
    while guess != answer:
        print(f"You have {turns} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        turns = check_answer(guess, answer, turns)
        if guess == answer:
            return
        if turns == 0:
            print("You've run out of guesses, you lose.")
            return
        else:
            print("Guess Again.")
game()
