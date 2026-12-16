"""
Text-Based Quiz Game
--------------------
Features:
  * Multiple-choice questions (A/B/C/D)
  * Keeps score while you play
  * Displays results (score, percentage, grade, review) at the end
  * Option to play again
"""

import random

# ----------------------------------------------------------------------
# Question bank: each question is a dictionary with
#   "question"    -> the question text
#   "options"     -> dictionary of choices (A, B, C, D)
#   "answer"      -> the key of the correct option
# ----------------------------------------------------------------------
QUESTIONS = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": {"A": "func", "B": "def", "C": "function", "D": "define"},
        "answer": "B",
    },
    {
        "question": "What is the output of print(type(5.0))?",
        "options": {"A": "<class 'int'>", "B": "<class 'str'>",
                    "C": "<class 'float'>", "D": "<class 'double'>"},
        "answer": "C",
    },
    {
        "question": "Which data type is immutable in Python?",
        "options": {"A": "List", "B": "Dictionary", "C": "Set", "D": "Tuple"},
        "answer": "D",
    },
    {
        "question": "Which symbol is used for single-line comments in Python?",
        "options": {"A": "//", "B": "#", "C": "/* */", "D": "--"},
        "answer": "B",
    },
    {
        "question": "What does len([1, 2, 3, 4]) return?",
        "options": {"A": "3", "B": "5", "C": "4", "D": "Error"},
        "answer": "C",
    },
    {
        "question": "Which of these is used to take input from the user?",
        "options": {"A": "scan()", "B": "input()", "C": "read()", "D": "get()"},
        "answer": "B",
    },
    {
        "question": "What is the result of 7 // 2 in Python?",
        "options": {"A": "3.5", "B": "4", "C": "3", "D": "2"},
        "answer": "C",
    },
    {
        "question": "Which loop is used to iterate over a sequence in Python?",
        "options": {"A": "for", "B": "foreach", "C": "repeat", "D": "loop"},
        "answer": "A",
    },
    {
        "question": "Which file extension is used for Python files?",
        "options": {"A": ".pt", "B": ".pyt", "C": ".py", "D": ".python"},
        "answer": "C",
    },
    {
        "question": "What is the correct way to create an empty list?",
        "options": {"A": "list = ()", "B": "list = {}", "C": "list = []",
                    "D": "list = <>"},
        "answer": "C",
    },
]

POINTS_PER_QUESTION = 1


def show_welcome():
    """Print the welcome banner and rules."""
    print("=" * 50)
    print("          WELCOME TO THE PYTHON QUIZ GAME")
    print("=" * 50)
    print(f"There are {len(QUESTIONS)} multiple-choice questions.")
    print(f"Each correct answer gives you {POINTS_PER_QUESTION} point.")
    print("Type A, B, C or D to answer. Good luck!\n")


def get_valid_answer(valid_keys):
    """Keep asking until the user enters a valid option letter."""
    while True:
        choice = input("Your answer: ").strip().upper()
        if choice in valid_keys:
            return choice
        print(f"  Invalid input! Please enter one of: {', '.join(valid_keys)}")


def ask_question(number, total, q):
    """Display one question, take the answer and return True/False."""
    print(f"\nQuestion {number}/{total}")
    print(q["question"])
    for key, text in q["options"].items():
        print(f"  {key}. {text}")

    user_choice = get_valid_answer(list(q["options"].keys()))

    if user_choice == q["answer"]:
        print("  ✔ Correct!")
        return True, user_choice

    correct_text = q["options"][q["answer"]]
    print(f"  ✘ Wrong! The correct answer is {q['answer']}. {correct_text}")
    return False, user_choice


def get_grade(percentage):
    """Return a grade/remark based on the percentage."""
    if percentage >= 90:
        return "A+ (Excellent!)"
    elif percentage >= 75:
        return "A (Very Good)"
    elif percentage >= 60:
        return "B (Good)"
    elif percentage >= 40:
        return "C (Average - keep practising)"
    return "D (Needs improvement)"


def show_results(score, total, wrong_list):
    """Display the final score summary and review of wrong answers."""
    max_score = total * POINTS_PER_QUESTION
    percentage = (score / max_score) * 100

    print("\n" + "=" * 50)
    print("                 FINAL RESULTS")
    print("=" * 50)
    print(f"Total Questions : {total}")
    print(f"Correct Answers : {score // POINTS_PER_QUESTION}")
    print(f"Wrong Answers   : {len(wrong_list)}")
    print(f"Score           : {score}/{max_score}")
    print(f"Percentage      : {percentage:.1f}%")
    print(f"Grade           : {get_grade(percentage)}")

    if wrong_list:
        print("\n--- Review of Incorrect Answers ---")
        for item in wrong_list:
            print(f"\nQ: {item['question']}")
            print(f"   Your answer   : {item['your']}")
            print(f"   Correct answer: {item['correct']}")
    else:
        print("\nPerfect score! You answered everything correctly!")
    print("=" * 50)


def play_quiz():
    """Run one full round of the quiz."""
    score = 0
    wrong_list = []

    # Shuffle so the order is different each time
    questions = QUESTIONS[:]
    random.shuffle(questions)

    for number, q in enumerate(questions, start=1):
        is_correct, user_choice = ask_question(number, len(questions), q)

        if is_correct:
            score += POINTS_PER_QUESTION
        else:
            wrong_list.append({
                "question": q["question"],
                "your": f"{user_choice}. {q['options'][user_choice]}",
                "correct": f"{q['answer']}. {q['options'][q['answer']]}",
            })

        print(f"  Current score: {score}")

    show_results(score, len(questions), wrong_list)


def main():
    """Main program loop with a play-again option."""
    show_welcome()
    while True:
        play_quiz()
        again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThanks for playing! Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
