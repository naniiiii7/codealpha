#!/usr/bin/env python3
"""Simple text-based Hangman game
Predefined words: 5 small words
Limit incorrect guesses to 6
Run: python main.py
"""

import random
import sys

WORDS = ["python", "hangman", "earth", "rocket", "matrix"]

MAX_INCORRECT = 6

def choose_word():
    return random.choice(WORDS).lower()

def display_state(secret, guesses):
    displayed = ' '.join([c if c in guesses else '_' for c in secret])
    return displayed

def play():
    secret = choose_word()
    guesses = set()
    incorrect = 0

    print("\nWelcome to Hangman!\n")
    while incorrect < MAX_INCORRECT and set(secret) - guesses:
        print(f"Word: {display_state(secret, guesses)}")
        print(f"Incorrect guesses left: {MAX_INCORRECT - incorrect}")
        print(f"Guessed letters: {' '.join(sorted(guesses)) if guesses else '(none)'}")
        guess = input("Enter a letter (or type 'quit' to exit): ").strip().lower()

        if guess == 'quit':
            print("Thanks for playing. Goodbye!")
            sys.exit(0)
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetical character.\n")
            continue

        if guess in guesses:
            print("You've already guessed that letter. Try another.\n")
            continue

        guesses.add(guess)
        if guess not in secret:
            incorrect += 1
            print(f"Wrong guess: '{guess}'.\n")
        else:
            print(f"Nice! '{guess}' is in the word.\n")

    if set(secret) - guesses:
        print(f"Game over. You ran out of guesses. The word was: {secret}")
    else:
        print(f"Congratulations! You guessed the word: {secret}")


if __name__ == '__main__':
    play()
