import random

secret = random.randint(1, 50)
attempts = 0
max_attempts = 7

print("Guess the number between 1 and 50. You have 7 attempts.")
while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess < secret:
        print("Too low.")
    elif guess > secret:
        print("Too high.")
    else:
        print(f"Correct! You guessed it in {attempts} tries.")
        break
else:
    print(f"Sorry, you've used all attempts. The number was {secret}.")
