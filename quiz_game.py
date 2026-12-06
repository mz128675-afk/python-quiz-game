#!/usr/bin/env python3
"""Quiz Game (CLI) — Mirza Zubair, Project #19

A multiple-choice quiz in the terminal: pick a topic, answer
questions, get instant feedback with an explanation, and see your
score, time and full answer review at the end. Best scores are
saved in scores.json, so you can beat your own record.

How it works
    * 4 topics (Python, Web Development, Databases & SQL,
      Computer Basics) — 10 questions each, or play Mixed (all 40).
    * 5 or 10 questions per round, picked at random.
    * The 4 answer options are shuffled every time, so the correct
      answer is never in the same place twice.
    * One 50:50 lifeline per round: type H to remove two wrong
      options (you can still use it only once).
    * Type Q at any question to quit the round early.
    * Wrong input is re-asked — the program never crashes.

Set the environment variable QUIZ_SEED to a number to make the
shuffle repeatable (useful for testing / demo runs):
    QUIZ_SEED=42 python3 quiz_game.py

Run it:
    python3 quiz_game.py

Check the code works:
    python3 test_quiz_game.py
"""

import json
import os
import random
import time
from datetime import date

from questions import QUESTION_BANK, all_topics, questions_for

SCORES_FILE = "scores.json"
LETTERS = ["A", "B", "C", "D"]


# ----------------------------------------------------------------------
# Pure logic — these functions do the real work and are covered by tests
# ----------------------------------------------------------------------

def prepare_question(question, rng=None):
    """Shuffle a question's options and return (options, correct_letter).

    The correct option text is tracked through the shuffle, so the
    returned letter always points at the right answer.
    """
    rng = rng or random
    order = list(range(len(question["options"])))
    rng.shuffle(order)
    options = [question["options"][i] for i in order]
    correct_index = order.index(question["answer"])
    return options, LETTERS[correct_index]


def fifty_fifty(options, correct_letter):
    """50:50 lifeline — keep the correct option + one random wrong one.

    Returns a sorted list of the two letters that stay visible.
    The correct answer is always one of them.
    """
    correct = LETTERS.index(correct_letter)
    wrong = [i for i in range(len(options)) if i != correct]
    keep = sorted([correct, random.choice(wrong)])
    return [LETTERS[i] for i in keep]


def score_message(score, total):
    """A message for the final result, based on the percentage."""
    if total == 0:
        return "No questions answered."
    percent = score / total * 100
    if percent == 100:
        return "Perfect score — outstanding!"
    if percent >= 80:
        return "Excellent — you really know this topic!"
    if percent >= 60:
        return "Good job — a little more practice and you'll ace it."
    if percent >= 40:
        return "Not bad — review the explanations below and try again."
    return "Keep practising — play again and beat this score!"


def format_time(seconds):
    """Seconds as mm:ss, e.g. 95 -> '01:35'."""
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes:02d}:{secs:02d}"


def load_best_scores(path=SCORES_FILE):
    """Load saved best scores ({} if the file does not exist yet)."""
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def save_best_score(topic, score, total, path=SCORES_FILE):
    """Save a new best score for a topic. Returns True if it is a record.

    A score only counts as a best if it beats the saved one for the
    same number of questions (a 5/5 is not compared with a 9/10).
    """
    scores = load_best_scores(path)
    key = f"{topic} ({total} questions)"
    old = scores.get(key)
    if old and old["score"] >= score:
        return False
    scores[key] = {
        "score": score,
        "total": total,
        "percent": round(score / total * 100, 1) if total else 0,
        "date": date.today().isoformat(),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=2)
    return True


def best_for(topic, total, path=SCORES_FILE):
    """Return the saved best score dict for a topic, or None."""
    return load_best_scores(path).get(f"{topic} ({total} questions)")


# ----------------------------------------------------------------------
# Input helpers — wrong input is re-asked, the program never crashes
# ----------------------------------------------------------------------

def ask_menu_choice(prompt, valid):
    """Ask for one of `valid` (a string like '012'). Re-asks on bad input."""
    while True:
        answer = input(prompt).strip()
        if answer in valid:
            return answer
        print(f"  Please choose one of: {', '.join(valid)}.")


def ask_int(prompt, minimum, maximum, default):
    """Ask for a whole number in range. Enter takes the default."""
    while True:
        answer = input(f"{prompt} [{default}]: ").strip()
        if answer == "":
            return default
        try:
            value = int(answer)
        except ValueError:
            print(f"  That is not a whole number — try again "
                  f"({minimum}-{maximum}).")
            continue
        if value < minimum or value > maximum:
            print(f"  Must be between {minimum} and {maximum} — try again.")
            continue
        return value


def ask_yes_no(prompt, default=True):
    """Ask a yes/no question. Enter takes the default (Y or N shown)."""
    hint = "Y/n" if default else "y/N"
    while True:
        answer = input(f"{prompt} ({hint}): ").strip().lower()
        if answer == "":
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def ask_answer(allowed_letters, lifeline_available):
    """Ask for an answer letter. Accepts A-D (or 1-4), Q to quit,
    and H for the 50:50 lifeline (only while it is still available).

    Returns the letter chosen, 'Q' to quit, or 'H' for the lifeline.
    """
    while True:
        answer = input("  Your answer (A-D, Q to quit"
                       + (", H for 50:50" if lifeline_available else "")
                       + "): ").strip().upper()
        if answer in ("Q", "H") and (answer != "H" or lifeline_available):
            return answer
        if answer in ("1", "2", "3", "4"):
            answer = LETTERS[int(answer) - 1]
        if answer in allowed_letters:
            return answer
        print("  That is not one of the options shown — try again.")


# ----------------------------------------------------------------------
# One round of the quiz
# ----------------------------------------------------------------------

def play_round(topic, count):
    """Play one round: `count` questions from `topic`.

    Returns (score, answered) so the caller can show the result.
    """
    pool = questions_for(topic)
    random.shuffle(pool)
    chosen = pool[:count]
    score = 0
    answered = 0
    lifeline_available = True
    review = []
    start = time.time()

    for number, question in enumerate(chosen, 1):
        options, correct_letter = prepare_question(question)
        visible = list(LETTERS)
        print()
        print(f"  Question {number} of {count}  [{topic}]")
        print(f"  {question['q']}")
        for letter, text in zip(LETTERS, options):
            print(f"    {letter}. {text}")

        while True:
            answer = ask_answer(visible, lifeline_available)
            if answer == "Q":
                print("\n  Round ended early — here is your result so far.")
                return finish_round(score, answered, review, start)
            if answer == "H":
                lifeline_available = False
                visible = fifty_fifty(options, correct_letter)
                print("  50:50! Two wrong options removed:")
                for letter in visible:
                    print(f"    {letter}. {options[LETTERS.index(letter)]}")
                continue
            break

        answered += 1
        chosen_text = options[LETTERS.index(answer)]
        correct_text = options[LETTERS.index(correct_letter)]
        is_correct = answer == correct_letter
        if is_correct:
            score += 1
            print(f"  Correct!  ({score}/{answered} so far)")
        else:
            print(f"  Wrong — the correct answer was "
                  f"{correct_letter}. {correct_text}")
        print(f"  Why: {question['why']}")
        review.append({
            "question": question["q"],
            "your_answer": f"{answer}. {chosen_text}",
            "correct_answer": f"{correct_letter}. {correct_text}",
            "correct": is_correct,
        })

    return finish_round(score, answered, review, start)


def finish_round(score, answered, review, start):
    """Show the final result + full review. Returns (score, answered)."""
    elapsed = time.time() - start
    print()
    print("  " + "=" * 44)
    print(f"  RESULT: {score} out of {answered} correct"
          + (f"  ({round(score / answered * 100)}%)" if answered else ""))
    print(f"  {score_message(score, answered)}")
    print(f"  Time taken: {format_time(elapsed)}"
          + (f"  (about {round(elapsed / answered)}s per question)"
             if answered else ""))
    print("  " + "=" * 44)
    if review:
        print()
        print("  --- Answer review ---")
        for i, item in enumerate(review, 1):
            mark = "✓" if item["correct"] else "✗"
            print(f"  {i}. {mark} {item['question']}")
            print(f"     You said: {item['your_answer']}")
            if not item["correct"]:
                print(f"     Correct:  {item['correct_answer']}")
    return score, answered


# ----------------------------------------------------------------------
# Menu actions
# ----------------------------------------------------------------------

def choose_topic():
    """Let the player pick a topic. Returns the topic name."""
    topics = all_topics() + ["Mixed"]
    print("\n  Choose a topic:")
    for i, name in enumerate(topics, 1):
        count = len(questions_for(name))
        print(f"    {i}. {name} ({count} questions)")
    choice = ask_menu_choice("  Topic (1-5): ", "12345")
    return topics[int(choice) - 1]


def play_quiz():
    """Menu option 1: set up and play a round, then offer a replay."""
    topic = choose_topic()
    count = ask_int("  How many questions", 1,
                    min(10, len(questions_for(topic))), 5)
    while True:
        old_best = best_for(topic, count)
        score, answered = play_round(topic, count)
        if answered:
            if save_best_score(topic, score, answered):
                print(f"\n  New best score for {topic} "
                      f"({answered} questions)! Well done!")
            elif old_best:
                print(f"\n  Best score for {topic} ({answered} questions): "
                      f"{old_best['score']}/{old_best['total']} "
                      f"({old_best['percent']}%) on {old_best['date']}.")
        if not ask_yes_no("\n  Play again (same topic)?", False):
            break


def show_how_to_play():
    print("""
  --- How to play ---
  1. Pick a topic — Python, Web Development, Databases & SQL,
     Computer Basics, or Mixed (all 40 questions together).
  2. Choose how many questions: 1 to 10 per round.
  3. Each question has 4 options (A, B, C, D). Type the letter
     of your answer — or the number 1-4, if that is easier.
  4. After every answer you see at once whether it was right,
     plus a short explanation of why.
  5. You have ONE 50:50 lifeline per round: type H and two wrong
     options disappear. Use it on the hardest question!
  6. Type Q at any question to stop the round early.
  7. At the end you get your score, your time, and a full review
     of every question. Your best score per topic is saved in
     scores.json — try to beat it next time!
    """)


def show_best_scores():
    scores = load_best_scores()
    print("\n  --- Best scores ---")
    if not scores:
        print("  No scores saved yet — play a round first!")
        return
    for key in sorted(scores):
        best = scores[key]
        print(f"  {key}: {best['score']}/{best['total']} "
              f"({best['percent']}%) — {best['date']}")


def show_menu():
    print()
    print("=" * 50)
    print("  QUIZ GAME  —  Mirza Zubair")
    print("  Test yourself: Python, Web, SQL & Computer Basics")
    print("=" * 50)
    print("  1. Play a quiz")
    print("  2. How to play")
    print("  3. Best scores")
    print("  0. Exit")
    print("-" * 50)


def main():
    seed = os.environ.get("QUIZ_SEED")
    if seed is not None:
        try:
            random.seed(int(seed))
        except ValueError:
            pass
    print()
    print("Welcome to the Quiz Game!")
    print("Answer questions, learn from the explanations, beat your best.")
    print(f"({len(questions_for('Mixed'))} questions across "
          f"{len(all_topics())} topics — good luck!)")
    while True:
        show_menu()
        choice = ask_menu_choice("Your choice (0-3): ", "0123")
        if choice == "1":
            play_quiz()
        elif choice == "2":
            show_how_to_play()
        elif choice == "3":
            show_best_scores()
        elif choice == "0":
            print("\nGoodbye — keep learning, and come back to beat "
                  "your best score!")
            break


if __name__ == "__main__":
    main()
