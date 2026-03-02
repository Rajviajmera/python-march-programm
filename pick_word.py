import random

def pick_random_word():
  with open("sowpods.txt", "r") as file:
    for line in file:
      words=line.strip()

  return random.choice(words)


# Call the function
random_word = pick_random_word()
print("Random word:", random_word)