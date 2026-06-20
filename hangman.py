import random

# ─────────────────────────────────────────
#  Predefined word list
# ─────────────────────────────────────────
WORDS = ["python", "guitar", "jungle", "rocket", "castle"]

# ─────────────────────────────────────────
#  Hangman ASCII art stages (0 = fresh, 6 = dead)
# ─────────────────────────────────────────
HANGMAN_STAGES = [
    # 0 wrong guesses
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    # 1 wrong guess
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    # 2 wrong guesses
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    # 3 wrong guesses
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    # 4 wrong guesses
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    # 5 wrong guesses
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    # 6 wrong guesses — game over
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
]

# ─────────────────────────────────────────
#  Helper: display the current word state
# ─────────────────────────────────────────
def display_word(secret_word, guessed_letters):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )

# ─────────────────────────────────────────
#  Helper: check if the player has won
# ─────────────────────────────────────────
def player_has_won(secret_word, guessed_letters):
    return all(letter in guessed_letters for letter in secret_word)

# ─────────────────────────────────────────
#  Main game loop
# ─────────────────────────────────────────
def play_hangman():
    print("=" * 40)
    print("       Welcome to HANGMAN!")
    print("=" * 40)

    secret_word = random.choice(WORDS)
    guessed_letters = set()      # letters the player has tried
    wrong_guesses   = 0
    max_wrong       = 6

    while wrong_guesses < max_wrong:
        # ── Show current hangman stage ──
        print(HANGMAN_STAGES[wrong_guesses])

        # ── Show word progress ──
        print(f"Word : {display_word(secret_word, guessed_letters)}")
        print(f"Wrong guesses left : {max_wrong - wrong_guesses}")

        # ── Show letters already tried ──
        if guessed_letters:
            print(f"Letters tried : {', '.join(sorted(guessed_letters))}")
        print()

        # ── Get player input ──
        guess = input("Guess a letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("⚠  Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print(f"⚠  You already guessed '{guess}'. Try a different letter.\n")
            continue

        # Record the guess
        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"✔  Good guess! '{guess}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"✘  '{guess}' is NOT in the word.\n")

        # Check for win
        if player_has_won(secret_word, guessed_letters):
            print(HANGMAN_STAGES[wrong_guesses])
            print(f"🎉  You won! The word was: {secret_word.upper()}")
            break
    else:
        # Player ran out of guesses
        print(HANGMAN_STAGES[max_wrong])
        print(f"💀  Game over! The word was: {secret_word.upper()}")

    print()

# ─────────────────────────────────────────
#  Entry point — supports replay
# ─────────────────────────────────────────
if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("Play again? (yes / no): ").strip().lower()
        if again not in ("yes", "y"):
            print("Thanks for playing! Goodbye. 👋")
            break
        print()
