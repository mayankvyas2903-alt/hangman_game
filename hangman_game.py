import random

def choose_word():
    words = ["python", "hangman", "programming", "computer", "keyboard"]
    return random.choice(words)

def display_hangman(wrong_guesses):
    stages = [
        """
           ------
           |    |
           |
           |
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |    |
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   /
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / \\
           |
        --------
        """
    ]
    return stages[wrong_guesses]

def play_hangman():
    word = choose_word()
    guessed_letters = []
    word_letters_guessed = ["_"] * len(word)
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("Welcome to Hangman!")
    print("Try to guess the word one letter at a time.")

    while wrong_guesses < max_wrong_guesses and "_" in word_letters_guessed:
        print(display_hangman(wrong_guesses))
        print("Word: " + " ".join(word_letters_guessed))
        print(f"Wrong guesses remaining: {max_wrong_guesses - wrong_guesses}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.\n")
            for index, letter in enumerate(word):
                if letter == guess:
                    word_letters_guessed[index] = guess
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    print(display_hangman(wrong_guesses))

    if "_" not in word_letters_guessed:
        print(f"Congratulations! You guessed the word: '{word}'")
    else:
        print(f"Game over! You've been hanged. The word was: '{word}'")

def main():
    play_again = "yes"
    while play_again == "yes":
        play_hangman()
        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    print("Thanks for playing Hangman!")

if __name__ == "__main__":
    main()