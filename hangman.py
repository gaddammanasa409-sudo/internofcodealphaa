import random

WORDS = ["python", "computer", "program", "keyboard", "internet"]
MAX_WRONG = 6


def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("Welcome to Hangman!")

    while wrong < MAX_WRONG:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Guessed letters:", ", ".join(guessed))
        print("Chances left:", MAX_WRONG - wrong)

        if "_" not in display:
            print("\nYou win! The word was", word)
            return

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that letter.")
        else:
            guessed.append(guess)
            if guess in word:
                print("Correct!")
            else:
                wrong += 1
                print("Wrong!")

    # The last guess was wrong and no chances are left
    print("\nGame over! The word was", word)


if __name__ == "__main__":
    play()
