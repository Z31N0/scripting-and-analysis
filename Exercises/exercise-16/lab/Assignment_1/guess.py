import random


def number_guessing_game():
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100. Can you guess it in {max_attempts} tries?")

    while attempts < max_attempts:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try a higher number.")
            elif guess > secret_number:
                print("Too high! Try a lower number.")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts!")
                return

            remaining_attempts = max_attempts - attempts
            print(f"Attempts left: {remaining_attempts}")


    print(f"\nGame over! The number was {secret_number}. Better luck next time!")


if __name__ == "__main__":
    number_guessing_game()