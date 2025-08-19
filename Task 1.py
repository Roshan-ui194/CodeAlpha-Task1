# Hangman Game - Task 1
# Guess the word letter by letter before running out of chances

import random

# Predefined list of 5 words
words = ["python", "hangman", "program", "code", "alpha"]

# Randomly select a word from the list
word_to_guess = random.choice(words)

# Create a list of underscores for each letter in the word
guessed_word = ["_"] * len(word_to_guess)

# Keep track of guessed letters
guessed_letters = []

# Number of allowed incorrect guesses
max_attempts = 6
attempts_left = max_attempts

print("=== Hangman Game ===")
print("Guess the word! You have", attempts_left, "incorrect attempts allowed.")
print(" ".join(guessed_word))

# Game loop
while attempts_left > 0 and "_" in guessed_word:
    guess = input("Enter a letter: ").lower()

    # Check if letter is already guessed
    if guess in guessed_letters:
        print("You already guessed that letter! Try again.")
        continue

    guessed_letters.append(guess)

    # If the guess is correct
    if guess in word_to_guess:
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                guessed_word[i] = guess
        print("Correct guess!")
    else:
        attempts_left -= 1
        print(f"Wrong guess! Attempts left: {attempts_left}")

    # Show the current progress
    print(" ".join(guessed_word))

# Game result
if "_" not in guessed_word:
    print("\n🎉 Congratulations! You guessed the word:", word_to_guess)
else:
    print("\n❌ Game Over! The word was:", word_to_guess)
