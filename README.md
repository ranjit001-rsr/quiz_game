# Text-Based Quiz Game (Python)

A simple command-line quiz game that asks multiple-choice questions, keeps score while you play, and displays detailed results at the end.

## Features

- 10 multiple-choice questions (options A, B, C, D)
- Instant feedback after every answer (correct / wrong, with the right answer shown)
- Live score tracking during the quiz
- Input validation: invalid entries are rejected and the question is asked again
- Questions are shuffled each round
- Final results: total questions, correct and wrong answers, score, percentage and grade
- Review of incorrect answers at the end
- Play-again option

## Requirements

- Python 3.6 or higher
- No external libraries needed (uses only the built-in `random` module)

## How to Run

1. Save `quiz_game.py` in a folder.
2. Open a terminal or command prompt in that folder.
3. Run:

```bash
python quiz_game.py
```

(On some systems use `python3 quiz_game.py`.)

## How to Play

1. Read the question and the four options.
2. Type the letter of your answer (A, B, C or D) and press Enter.
3. You will see whether you were right, and your current score.
4. After the last question, your final result and grade are shown.
5. Type `yes` to play again or `no` to exit.

## Sample Output

```
==================================================
          WELCOME TO THE PYTHON QUIZ GAME
==================================================
There are 10 multiple-choice questions.
Each correct answer gives you 1 point.
Type A, B, C or D to answer. Good luck!

Question 1/10
Which keyword is used to define a function in Python?
  A. func
  B. def
  C. function
  D. define
Your answer: B
  ✔ Correct!
  Current score: 1
...
==================================================
                 FINAL RESULTS
==================================================
Total Questions : 10
Correct Answers : 8
Wrong Answers   : 2
Score           : 8/10
Percentage      : 80.0%
Grade           : A (Very Good)
==================================================
```

## Grading Scale

| Percentage | Grade |
|-----------|-------|
| 90% and above | A+ (Excellent) |
| 75% – 89% | A (Very Good) |
| 60% – 74% | B (Good) |
| 40% – 59% | C (Average) |
| Below 40% | D (Needs improvement) |

## Project Structure

```
quiz_game.py   # Main program
README.md      # Project documentation
```

## Code Overview

| Function | Purpose |
|----------|---------|
| `show_welcome()` | Prints the welcome banner and rules |
| `get_valid_answer()` | Repeats the prompt until the user enters a valid option |
| `ask_question()` | Displays one question and checks the answer |
| `get_grade()` | Converts the percentage into a grade |
| `show_results()` | Prints the final score summary and review |
| `play_quiz()` | Runs one complete round of the quiz |
| `main()` | Starts the game and handles the play-again loop |

## Adding Your Own Questions

Open `quiz_game.py` and add a new dictionary to the `QUESTIONS` list:

```python
{
    "question": "Your question here?",
    "options": {"A": "Option 1", "B": "Option 2", "C": "Option 3", "D": "Option 4"},
    "answer": "B",
},
```

The `answer` must be the letter of the correct option.

## Concepts Used

- Lists and dictionaries
- Functions
- Loops (`for`, `while`)
- Conditional statements (`if`, `elif`, `else`)
- String formatting (f-strings)
- Input validation
- The `random` module

Your Name – Roll No. – Class/Course
