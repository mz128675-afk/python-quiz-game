# Python Quiz Game (CLI)

A multiple-choice quiz in the terminal — pick a topic, answer questions, get instant feedback with an explanation, and try to beat your best score. The questions cover the subjects Mirza is actually studying.

## Features

- **40 questions across 4 topics** — Python, Web Development, Databases & SQL, Computer Basics (10 each), or play **Mixed** (all 40 together)
- **5 or 10 questions per round**, picked at random — no two rounds are the same
- **Shuffled answer options** — the correct answer is never in the same place twice
- **Instant feedback + explanation** after every answer, so you learn as you play
- **One 50:50 lifeline per round** — type `H` to remove two wrong options
- **Score, time and full answer review** at the end of every round
- **Best scores saved** in `scores.json` — one best per topic and round length, with the date
- **Validation on every input** — a wrong letter, number or menu choice is re-asked, never crashes; type `Q` at any question to stop the round early

## Tech used

- Python 3 — standard library only (`random`, `json`, `time`, `os`), no extra packages to install
- Lists, dictionaries, functions, loops and conditionals — the same ideas as the web quiz (Project #11), in Python

## How to run

```bash
python3 quiz_game.py
```

Pick from the menu: play a quiz, read how to play, or view your best scores.

To check the code works:

```bash
python3 test_quiz_game.py
```

To make the shuffle repeatable (same questions in the same order — handy for a demo):

```bash
QUIZ_SEED=42 python3 quiz_game.py
```

## Sample run

A full round — Python topic, 5 questions, 5/5 correct, using the 50:50 lifeline on question 3. Full terminal output is in [`sample_run.txt`](sample_run.txt).

```
$ QUIZ_SEED=42 python3 quiz_game.py

Welcome to the Quiz Game!
(40 questions across 4 topics — good luck!)

  1. Play a quiz
  2. How to play
  3. Best scores
  0. Exit

  Question 1 of 5  [Python]
  What is the difference between a list and a tuple?
    A. A tuple can be changed, a list cannot
    B. A list can be changed, a tuple cannot
    C. A list is ordered, a tuple is not
    D. There is no difference
  Your answer (A-D, Q to quit, H for 50:50): B
  Correct!  (1/1 so far)
  Why: Lists are mutable (you can change them); tuples are immutable (fixed after creation).

  Question 3 of 5  [Python]
  What is the value of x after: x = 5 + 3 * 2 ?
    A. 11
    B. 10
    C. 13
    D. 16
  Your answer (A-D, Q to quit, H for 50:50): H
  50:50! Two wrong options removed:
    A. 11
    D. 16
  Your answer (A-D, Q to quit): A
  Correct!  (3/3 so far)
  Why: Multiplication first: 3 * 2 = 6, then 5 + 6 = 11.

  ============================================
  RESULT: 5 out of 5 correct  (100%)
  Perfect score — outstanding!
  Time taken: 00:00  (about 0s per question)
  ============================================

  New best score for Python (5 questions)! Well done!
```

## Files

| File | What it is |
|------|-----------|
| `quiz_game.py` | The program — menu, game loop, lifeline, scoring, best scores |
| `questions.py` | The question bank — 40 questions with answers + explanations |
| `sample_run.txt` | Real terminal output of a full sample round (5/5, lifeline used) |
| `test_quiz_game.py` | 289 checks: question bank, shuffling, lifeline, scoring, save/load |
| `scores.json` | Created on first play — your saved best scores (not in the repo) |
| `README.md` | This file |
