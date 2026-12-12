import random

print("Welcome to the Number Guessing Game!")
print("I have selected a number between 0 and 100.")
print("You have only 10 attempts to guess it.\n")

number = random.randint(0, 100)
attempts = 0

while attempts < 10:
    try:
        guess = int(input("Guess the number: "))
    except ValueError:
        print("Please enter a valid whole number.")
        continue

    if not 0 <= guess <= 100:
        print("Please guess a number between 0 and 100.")
        continue

    attempts += 1

    if guess > number:
        print("TOO HIGH! Try Again.")
    elif guess < number:
        print("TOO LOW! Try Again.")
    else:
        print("Correct! You Won!")
        print("Total attempts:", attempts)
        break

    if attempts == 10:
        print("\nGame Over! Ghee Khatam!")
        print("The correct number was:", number)
    else:
        print("Attempts remaining:", 10 - attempts)
        print()
