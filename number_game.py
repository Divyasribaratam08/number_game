import random


def main():
    secret_number = random.randint(1, 100)  # 1 to 100
    user_guess = 0
    attempts = 0

    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it!")

    while user_guess != secret_number:
        user_guess = int(input("Enter your guess: "))
        attempts += 1

        if user_guess > secret_number:
            print("Too high! Try again.")

        elif user_guess < secret_number:
            print("Too low! Try again.")

        else:
            print("Correct! You guessed the number.")
            print(f"Total attempts: {attempts}")


if __name__ == "__main__":
    main()