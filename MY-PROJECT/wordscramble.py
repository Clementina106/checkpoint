"""Word Scramble - a command-line word puzzle game.

Features: easy / medium / hard word lists, hints, 3 attempts per word,
a countdown timer, streak bonuses, final statistics and a saved
high-score leaderboard.
"""

import json
import random
import time

# ======================================================================
# PART 1 - BEFORE THE ROUND (Presenter 1)
# Word lists, game settings, scrambling and the player's choices
# ======================================================================

# Each word list maps a word to its hint.
EASY_WORDS = {
    "python": "A popular programming language (also a large snake)",
    "loop": "Repeats a block of code again and again",
    "hint": "A small clue that helps you solve a puzzle",
    "string": "Text in programming, such as 'hello'",
    "list": "An ordered collection of items written in square brackets",
    "debug": "To find and fix errors in your code",
    "syntax": "The rules that decide how code must be written",
    "femi": "A short first name",
    "mouse": "You click with it (also a small rodent)",
    "united": "Joined together (also part of a famous Manchester club's name)",
    "tuple": "An ordered Python collection that cannot be changed",
    "module": "A Python file whose code you can import and reuse",
    "server": "A computer that provides data or services to others",
    "client": "The side that asks a server for data or services",
    "script": "A small file of code that carries out a task",
    "editor": "Software where you write and change your code",
    "github": "A website for storing and sharing code online",
    "commit": "Saves a snapshot of your changes in Git",
    "branch": "A separate line of work in Git",
    "merge": "Combine the changes from one Git branch into another",
    "deploy": "Release software so real users can use it",
    "object": "An instance of a class",
    "method": "A function that belongs to a class",
    "laptop": "A portable computer",
    "screen": "The part of a device that displays what you see",
    "router": "A device that shares an internet connection around a building",
    "memory": "Where a computer keeps the data it is working on (RAM)",
}

MEDIUM_WORDS = {
    "variable": "A named container that stores a value",
    "function": "A reusable block of code that does one job",
    "chelsea": "A London football club nicknamed The Blues",
    "arsenal": "A London football club nicknamed The Gunners",
    "cornell": "A first name (also an Ivy League university)",
    "precious": "A first name that also means very valuable",
    "livewire": "A very energetic person, or a wire carrying electricity",
    "monitor": "A screen that shows what a computer is doing",
    "keyboard": "You type on it",
    "compiler": "Translates a whole program into machine code before it runs",
    "boolean": "A value that can only be True or False",
    "integer": "A whole number with no decimal part",
    "package": "A collection of Python modules you can install",
    "library": "A collection of ready-made code you can reuse",
    "network": "Connected computers that share data",
    "browser": "Software you use to visit websites, like Chrome",
    "program": "A set of instructions that a computer follows",
    "console": "A text window where a program shows its output",
    "terminal": "A text window where you type commands",
    "battery": "Stores the power in a phone or laptop",
    "printer": "Puts your documents on paper",
    "storage": "Where files are kept, such as a hard drive",
    "internet": "The global network that connects websites",
    "software": "Programs and apps, as opposed to physical parts",
    "hardware": "The physical parts of a computer",
    "database": "An organized collection of stored data",
    "password": "A secret word that protects your account",
    "argument": "A value you pass into a function when you call it",
    "juventus": "An Italian football club from Turin",
}

HARD_WORDS = {
    "developer": "A person who writes software",
    "clementina": "A girl's name that sounds like a small orange fruit",
    "manchester": "A large English city famous for two football clubs",
    "liverpool": "An English port city and football club nicknamed The Reds",
    "algorithm": "A step-by-step set of instructions for solving a problem",
    "interpreter": "The program that runs your Python code line by line",
    "dictionary": "A Python collection that stores key-value pairs",
    "framework": "A ready-made structure for building apps, such as Django or Flask",
    "recursion": "When a function calls itself",
    "iteration": "One pass through a loop",
    "parameter": "A variable named in a function's definition",
    "exception": "An error that happens while a program is running",
    "encryption": "Scrambling data so only the right people can read it",
    "processor": "The brain of a computer, also called the CPU",
    "barcelona": "A Spanish city and football club that plays at Camp Nou",
    "tottenham": "A north London football club nicknamed Spurs",
    "newcastle": "A football club from northeast England nicknamed The Magpies",
}

# Difficulty settings: points per correct word and seconds allowed per round.
LEVELS = {
    "easy": {"words": EASY_WORDS, "points": 100, "seconds": 45},
    "medium": {"words": MEDIUM_WORDS, "points": 200, "seconds": 40},
    "hard": {"words": HARD_WORDS, "points": 300, "seconds": 35},
}

MIN_ROUNDS = 3  
MAX_ROUNDS = 7
MAX_ATTEMPTS = 3
HINT_PENALTY = 20  # points lost when a hint is used
STREAK_BONUS = 25  # extra points for each correct answer after the first in a row
HINT_COMMAND = "?"  # not a real word, so it never clashes with a puzzle word
LEADERBOARD_FILE = "highscores.json"
LEADERBOARD_SIZE = 5
CELEBRATE = "🎉"  # delete the emoji if your terminal cannot display it


def scramble_word(word):
    """Return the word with its letters shuffled (never the same as the original)."""
    if len(set(word)) < 2:  # a word like "aaa" can't be scrambled
        return word

    letters = list(word) #here we are converting our letters into a string
    scrambled = word
    while scrambled == word:
        random.shuffle(letters)
        scrambled = "".join(letters)
    return scrambled


def select_words(difficulty, rounds):
    """Pick random words for the game. random.sample never repeats a word."""
    return random.sample(list(LEVELS[difficulty]["words"]), rounds)


def ask_name():
    """Ask for the player's name until something is typed."""
    while True:
        name = input("Enter your name: ").strip()
        if name:
            return name
        print("Your name can't be empty.")


def choose_difficulty():
    """Let the player pick easy, medium or hard (by number or by name)."""
    names = list(LEVELS)  # ["easy", "medium", "hard"]
    print("\nChoose a difficulty:")
    for number, name in enumerate(names, start=1):
        print(f"  {number}. {name.title()} - {LEVELS[name]['points']} points per word")

    while True: 
        choice = input("Your choice (1-3): ").strip().lower()
        if choice in names:
            return choice
        if choice in ("1", "2", "3"):
            return names[int(choice) - 1]
        print("Please type 1, 2 or 3 (or easy, medium, hard).")


def ask_rounds():
    #sks the player how many rounds they want. It uses try and except to handle situations where the player enters 
    # something that isn't a number. It then checks whether the number is within the allowed range of 3 to 7.
    """Ask how many rounds to play and keep asking until the answer is valid."""
    while True:
        answer = input(f"How many rounds do you want ({MIN_ROUNDS}-{MAX_ROUNDS})? ")
        try:
            rounds = int(answer)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if MIN_ROUNDS <= rounds <= MAX_ROUNDS:
            return rounds
        print(f"Please choose a number from {MIN_ROUNDS} to {MAX_ROUNDS}.")


# ======================================================================
# PART 2 - DURING THE ROUND (Presenter 2)
# One round: attempts, hint, countdown timer and the scoring rule
# ======================================================================


def play_round(word, hint, seconds):
    """Play one round. Return (solved, hint_used)."""
    print(f"\nScrambled word: {scramble_word(word).upper()}")
    print(f"{len(word)} letters | Type '{HINT_COMMAND}' for a hint (-{HINT_PENALTY} points)")

    start = time.monotonic()
    attempts = 0
    hint_used = False

    while attempts < MAX_ATTEMPTS:
        seconds_left = max(0, seconds - (time.monotonic() - start))
        print(f"Attempts remaining: {MAX_ATTEMPTS - attempts} | Time left: {seconds_left:.0f}s")
        guess = input("Guess: ").strip().lower()  # lower() makes it case-insensitive

        if time.monotonic() - start > seconds:
            print(f"Time's up! The word was: {word.upper()}")
            return False, hint_used

        if guess == HINT_COMMAND:
            print(f"Hint: {hint}")
            hint_used = True
            continue  # asking for a hint does not use up an attempt

        attempts += 1
        if guess == word:
            return True, hint_used
        print("Incorrect!")

    print(f"Out of attempts! The word was: {word.upper()}")
    return False, hint_used


def calculate_score(base_points, hint_used, streak):
    """Points for one correct answer: base points, minus the hint penalty, plus a streak bonus."""
    points = base_points
    if hint_used:
        points -= HINT_PENALTY
    points += (streak - 1) * STREAK_BONUS  # no bonus for the first answer in a streak
    return points


# ======================================================================
# PART 3 - AFTER THE ROUND (Presenter 3)
# The game loop, streaks, statistics, leaderboard and restart
# ======================================================================


def load_scores():
    """Read the saved leaderboard (an empty list if there is none yet)."""
    try:
        with open(LEADERBOARD_FILE, encoding="utf-8") as file:
            scores = json.load(file)
    except (OSError, ValueError):  # missing, unreadable or corrupted file
        return []
    return scores if isinstance(scores, list) else []


def save_score(name, score, difficulty):
    """Add this game to the leaderboard. Return (top scores, is_new_record)."""
    scores = load_scores()
    best = max((entry["score"] for entry in scores), default=0)
    is_record = score > best

    if score > 0:  # a game with no points doesn't belong on a leaderboard
        scores.append({"name": name, "score": score, "difficulty": difficulty})
        scores.sort(key=lambda entry: entry["score"], reverse=True)
        scores = scores[:LEADERBOARD_SIZE]

        try:
            with open(LEADERBOARD_FILE, "w", encoding="utf-8") as file:
                json.dump(scores, file, indent=2)
        except OSError:
            print("(Could not save the leaderboard.)")
    return scores, is_record


def show_leaderboard(scores):
    """Print the high-score table."""
    print("\n=== HIGH SCORES ===")
    if not scores:
        print("No scores yet - be the first!")
        return
    for place, entry in enumerate(scores, start=1):
        print(f"{place}. {entry['name']:<15} {entry['score']:>6}  ({entry['difficulty']})")


def display_results(name, stats):
    """Print the final game statistics."""
    print("\n=== GAME OVER ===")
    print(f"\nPlayer: {name}")
    print(f"\nRounds Played: {stats['rounds']}")
    print(f"Correct Answers: {stats['correct']}")
    print(f"Wrong Answers: {stats['wrong']}")
    print(f"Final Score: {stats['score']}")
    print(f"Best Streak: {stats['best_streak']}")


def play_game(name):
    """Play one complete game, then show the results and the leaderboard."""
    difficulty = choose_difficulty()
    level = LEVELS[difficulty]
    rounds = ask_rounds()
    words = select_words(difficulty, rounds)

    stats = {"rounds": 0, "correct": 0, "wrong": 0,
             "score": 0, "streak": 0, "best_streak": 0}

    for number, word in enumerate(words, start=1):
        print(f"\n--- Round {number} of {rounds} ---")
        solved, hint_used = play_round(word, level["words"][word], level["seconds"])
        stats["rounds"] += 1

        if solved:
            stats["correct"] += 1
            stats["streak"] += 1
            stats["best_streak"] = max(stats["best_streak"], stats["streak"])
            points = calculate_score(level["points"], hint_used, stats["streak"])
            stats["score"] += points
            print(f"Correct! {CELEBRATE}  +{points} points")
            if stats["streak"] > 1:
                print(f"Streak: {stats['streak']} in a row!")
        else:
            stats["wrong"] += 1
            stats["streak"] = 0  # a miss breaks the streak

        print(f"Score: {stats['score']}")

    display_results(name, stats)
    scores, is_record = save_score(name, stats["score"], difficulty)
    if is_record:
        print("\nNEW HIGH SCORE!")
    show_leaderboard(scores)


def main():
    print("=== WORD SCRAMBLE ===")
    name = ask_name()
    show_leaderboard(load_scores())

    while True:
        play_game(name)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("\nThanks for playing!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")