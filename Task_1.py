import random

# Predefined word list
words = ["apple", "banana", "orange", "grapes", "mango"]

# Choose a random word
word = random.choice(words)
guessed = ["_"] * len(word)  # Display blanks for the word
attempts = 6  # Incorrect guesses allowed
guessed_letters = []  # Keep track of guessed letters

print("Welcome to Hangman!")
print("Guess the word: ", " ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print(f"Good job! '{guess}' is in the word.")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print(f"Wrong guess! You have {attempts} attempts left.")

    print("Word: ", " ".join(guessed))

# Game result
if "_" not in guessed:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("❌ Game over! The word was:", word)
