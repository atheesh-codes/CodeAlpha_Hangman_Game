import random

words = ["apple", "tiger", "python", "school", "computer"]

word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")

    elif guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)

    else:
        print("Wrong guess!")
        guessed_letters.append(guess)
        wrong_guesses += 1

    print("Remaining attempts:", max_attempts - wrong_guesses)

if wrong_guesses == max_attempts:
    print("Game Over!")
    print("The correct word was:", word)