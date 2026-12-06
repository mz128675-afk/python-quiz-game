#!/usr/bin/env python3
"""Tests for the Python Quiz Game (Project #19).

Run with:
    python3 test_quiz_game.py

Covers: the question bank, option shuffling, the 50:50 lifeline,
score messages, time formatting, and best-score save/load.
"""

import json
import os
import random
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from questions import QUESTION_BANK, all_topics, questions_for
import quiz_game

PASSED = 0
FAILED = 0


def check(name, condition):
    global PASSED, FAILED
    if condition:
        PASSED += 1
        print(f"  PASS  {name}")
    else:
        FAILED += 1
        print(f"  FAIL  {name}")


def test_question_bank():
    print("\n-- Question bank --")
    check("4 topics in the bank", len(QUESTION_BANK) == 4)
    check("topic names are as expected",
          all_topics() == ["Python", "Web Development",
                           "Databases & SQL", "Computer Basics"])
    total = 0
    for topic, questions in QUESTION_BANK.items():
        check(f"{topic}: 10 questions", len(questions) == 10)
        total += len(questions)
        for i, q in enumerate(questions, 1):
            check(f"{topic} Q{i}: exactly 4 options",
                  len(q["options"]) == 4)
            check(f"{topic} Q{i}: answer index is 0-3",
                  isinstance(q["answer"], int) and 0 <= q["answer"] <= 3)
            check(f"{topic} Q{i}: all 4 options are different",
                  len(set(q["options"])) == 4)
            check(f"{topic} Q{i}: has a non-empty explanation",
                  isinstance(q.get("why"), str) and len(q["why"]) > 10)
            check(f"{topic} Q{i}: question text is non-empty",
                  isinstance(q["q"], str) and len(q["q"]) > 5)
    check("40 questions in total", total == 40)
    check("Mixed returns all 40 questions",
          len(questions_for("Mixed")) == 40)
    check("questions_for('Python') returns 10",
          len(questions_for("Python")) == 10)


def test_prepare_question():
    print("\n-- Option shuffling --")
    question = QUESTION_BANK["Python"][0]
    correct_text = question["options"][question["answer"]]
    # Over many shuffles the returned letter must always point at
    # the same correct option text.
    letters_seen = set()
    for seed in range(20):
        rng = random.Random(seed)
        options, letter = quiz_game.prepare_question(question, rng)
        check(f"shuffle seed {seed}: 4 options returned",
              len(options) == 4)
        check(f"shuffle seed {seed}: letter points at the right answer",
              options["ABCD".index(letter)] == correct_text)
        letters_seen.add(letter)
    check("shuffling moves the correct answer around "
          "(more than one letter seen)", len(letters_seen) > 1)
    # The correct answer text is always present exactly once.
    rng = random.Random(7)
    options, _ = quiz_game.prepare_question(question, rng)
    check("correct answer appears exactly once after shuffling",
          options.count(correct_text) == 1)


def test_fifty_fifty():
    print("\n-- 50:50 lifeline --")
    options = ["one", "two", "three", "four"]
    for correct in "ABCD":
        kept = quiz_game.fifty_fifty(options, correct)
        check(f"50:50 with correct {correct}: exactly 2 letters kept",
              len(kept) == 2)
        check(f"50:50 with correct {correct}: correct letter is kept",
              correct in kept)
        check(f"50:50 with correct {correct}: kept letters are valid",
              all(letter in "ABCD" for letter in kept))
    # Over many draws, each wrong option gets kept sometimes.
    kept_wrong = set()
    for _ in range(50):
        kept = quiz_game.fifty_fifty(options, "A")
        kept_wrong.update(k for k in kept if k != "A")
    check("50:50 keeps different wrong options over time",
          kept_wrong == {"B", "C", "D"})


def test_score_message():
    print("\n-- Score messages --")
    check("100% -> Perfect", "Perfect" in quiz_game.score_message(10, 10))
    check("90% -> Excellent", "Excellent" in quiz_game.score_message(9, 10))
    check("80% -> Excellent", "Excellent" in quiz_game.score_message(8, 10))
    check("70% -> Good job", "Good job" in quiz_game.score_message(7, 10))
    check("60% -> Good job", "Good job" in quiz_game.score_message(6, 10))
    check("50% -> Not bad", "Not bad" in quiz_game.score_message(5, 10))
    check("40% -> Not bad", "Not bad" in quiz_game.score_message(4, 10))
    check("30% -> Keep practising",
          "Keep practising" in quiz_game.score_message(3, 10))
    check("0/0 -> No questions", "No questions" in
          quiz_game.score_message(0, 0))


def test_format_time():
    print("\n-- Time formatting --")
    check("0 seconds -> 00:00", quiz_game.format_time(0) == "00:00")
    check("45 seconds -> 00:45", quiz_game.format_time(45) == "00:45")
    check("95 seconds -> 01:35", quiz_game.format_time(95) == "01:35")
    check("600 seconds -> 10:00", quiz_game.format_time(600) == "10:00")


def test_best_scores():
    print("\n-- Best scores (save/load) --")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "scores.json")
        check("no file yet -> empty scores",
              quiz_game.load_best_scores(path) == {})
        check("first save is a record",
              quiz_game.save_best_score("Python", 7, 10, path) is True)
        best = quiz_game.best_for("Python", 10, path)
        check("best score reads back 7/10",
              best is not None and best["score"] == 7
              and best["total"] == 10)
        check("worse score is not a record",
              quiz_game.save_best_score("Python", 5, 10, path) is False)
        check("better score is a record",
              quiz_game.save_best_score("Python", 9, 10, path) is True)
        check("best score is now 9/10",
              quiz_game.best_for("Python", 10, path)["score"] == 9)
        check("same score is not a record",
              quiz_game.save_best_score("Python", 9, 10, path) is False)
        check("a different question count is a separate best",
              quiz_game.save_best_score("Python", 4, 5, path) is True)
        check("other topic has no best yet",
              quiz_game.best_for("Web Development", 10, path) is None)
        # The file on disk is valid JSON with the expected shape.
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        check("scores file has 2 entries", len(data) == 2)
        check("saved entry has a date",
              "date" in data["Python (10 questions)"])
        # A broken file loads as empty instead of crashing.
        with open(path, "w", encoding="utf-8") as f:
            f.write("this is not json {{{")
        check("corrupt scores file loads as empty",
              quiz_game.load_best_scores(path) == {})


def main():
    print("Running Quiz Game tests...")
    test_question_bank()
    test_prepare_question()
    test_fifty_fifty()
    test_score_message()
    test_format_time()
    test_best_scores()
    print()
    print(f"{PASSED} passed, {FAILED} failed.")
    if FAILED:
        print("Some checks FAILED.")
        sys.exit(1)
    print("All checks passed!")


if __name__ == "__main__":
    main()
