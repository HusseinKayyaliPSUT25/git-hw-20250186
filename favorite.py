import random

def guess_the_number():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("Welcome to the Guess the Number Game!")
    print("I have selected a number between 1 and 100. Can you guess it?")
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid integer.")


def computer_guess_the_number():
    secret_number = random.randint(1, 100)
    attempts = 0
    low = 1
    high = 100
    print("Computer is trying to guess the number between 1 and 100.")
    while True:
        guess = random.randint(low, high)
        attempts += 1
        print(f"Computer guesses: {guess}")
        if guess < secret_number:
            print("Too low!")
            low = guess + 1
        elif guess > secret_number:
            print("Too high!")
            high = guess - 1
        else:
            print(f"Computer guessed the number {secret_number} in {attempts} attempts.")
            break

guess_the_number()
computer_guess_the_number()