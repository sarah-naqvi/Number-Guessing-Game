import random

secret_number = random.randint(1,100)
attempts = 0

print("WELCOME TO THE NUMBER GUESSING GAME!")
print("GUESS A NUMBER BETWEEN 1 AND 100")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else :
        print(f"Congratulations! You guessed it in {attempts} attempts.") 
        break   