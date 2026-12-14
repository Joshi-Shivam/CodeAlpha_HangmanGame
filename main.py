import random
def play_hangman():
    words = ["python", "coding", "laptop", "random", "script"]
    random.shuffle(words)
    incorrect_guesses = 0
    max_incorrect = 6
    score = 0
    print("=== Welcome to Hangman ===")
    print(f"Solve all 5 words. Incorrect guesses allowed: {max_incorrect}\n")
    while words and incorrect_guesses < max_incorrect:
        secret_word = words.pop()
        guessed_letters = []
        print(f"--- Word {score + 1} ---")

        while incorrect_guesses < max_incorrect:
            display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
            print("Word:", " ".join(display_word))
            print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")

            if "_" not in display_word:
                score += 1
                print(f"Word solved: '{secret_word}'!\n")
                break

            guess = input("Enter a letter: ").strip().lower()

            if len(guess) != 1 or not guess.isalpha():
                print("Invalid input. Enter one letter.\n")
                continue

            if guess in guessed_letters:
                print("Letter already guessed.\n")
                continue

            guessed_letters.append(guess)

            if guess in secret_word:
                print("Guess is right!\n")
            else:
                incorrect_guesses += 1
                print("Guess is wrong!\n")

    if incorrect_guesses >= max_incorrect:
        print(f"Game Over! The word was '{secret_word}'. Words solved: {score}/5")
    else:
        print(f"You won! All {score} words solved!")
if __name__ == "__main__":
    play_hangman()