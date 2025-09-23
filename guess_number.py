import random

number_to_guess = random.randint(1, 50)
attempts = 0

while True:
    user_guess = int(input("Guess a number between 1 and 50: "))
    attempts += 1
    if user_guess < number_to_guess:
        print("Too low!")
    elif user_guess > number_to_guess:
        print("Too high!")
    else:
        print(f"Congratulations! You guessed the number in {attempts} attempts.")
        break

