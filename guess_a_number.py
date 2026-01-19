import art
import random

number = random.randint(1, 100)

def get_level():
    difficulty = input("Choose difficulty, 'easy' or 'hard': ").lower()

    if difficulty == "easy":
        return 10
    elif difficulty == "hard":
        return 5
    print("Invalid difficulty. Please follow the prompt.")
    return get_level()

def get_guess():
    number_guessed = input("Make a guess: ")
    if number_guessed.isdigit():
        return int(number_guessed)
    print("Invalid guess")
    return get_guess()

def higher_or_lower(guess):
    if guess > number:
        return "high"
    elif guess < number:
        return "low"
    return "Correct!"



print(art.logo)

print("I'm thinking of a number 1 - 100.")

guesses_left = get_level()

num_guessed = 0

while guesses_left > 0 and num_guessed != number:
    print(f"You have {guesses_left} attempts remaining to guess my number, choose wisely!")
    guesses_left -= 1
    num_guessed = get_guess()
    if num_guessed == number:
        print(f"Yes! {num_guessed} is correct!")
    else:
        print(f"Your guess, {num_guessed}, is too {higher_or_lower(num_guessed)}")

if num_guessed == number:
    print(f"You got it in {guesses_left} tries!")
else:
    print(f"You lost, the number was {number}, better luck next time!")
