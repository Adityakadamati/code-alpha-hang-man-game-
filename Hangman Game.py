
import random

def hangman():
    words = ["apple", "tiger", "python", "school", "flower"]

    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("===== HANGMAN GAME =====")

    while attempts > 0:
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Remaining attempts:", attempts)

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word:", word)
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts -= 1

    if attempts == 0:
        print("\nGame Over!")
        print("The correct word was:", word)


hangman()
