#Error checking solution
import random

number = random.randint(1, 9)
number_of_guesses = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 9: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if guess < 1 or guess > 9:
        print("Number must be between 1 and 9.")
        continue

    number_of_guesses += 1

    if guess == number:
        break
    else:
        print("Try again!")

print("You needed {} guesses to guess the number {}".format(number_of_guesses, number))