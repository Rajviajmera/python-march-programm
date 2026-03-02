import random
a = random.randint(1,9)
guess = 0
c = 0
while guess != a and guess != "exit":
    guess = input("Enter a guess between 1 to 9 :")

    if guess == "exit":
        break

    guess = int(guess)
    c += 1

    if guess < a:
        print("Too low")
    elif guess > a:
        print("Too high")
    else:
        print("Right!")
        print("You took only", c, "tries!")
