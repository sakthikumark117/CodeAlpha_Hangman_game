import random

words = ["apple", "tiger", "chair", "robot", "green"]
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("Hangman Game")

while wrong_guesses < max_wrong:
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)

    if display == word:
        print("You guessed the word!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess")
    else:
        print("Wrong guess")
        wrong_guesses += 1
        print("Remaining chances:", max_wrong - wrong_guesses)

if wrong_guesses == max_wrong:
    print("\nYou lost. The word was:", word)
