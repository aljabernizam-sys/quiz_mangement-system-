import json
import random
from datetime import datetime

PASS_PERCENTAGE = 50
RESULTS_FILE = "results.json"

QUESTIONS = [
    {
        "text": "Which keyword is used to define a function in Python?",
        "options": {"A": "func", "B": "def", "C": "function", "D": "define"},
        "answer": "B",
        "marks": 1,
    },
    {
        "text": "Which data type is ordered and mutable?",
        "options": {"A": "tuple", "B": "set", "C": "list", "D": "str"},
        "answer": "C",
        "marks": 1,
    },
    {
        "text": "What is the output of len({'a': 1, 'b': 2})?",
        "options": {"A": "1", "B": "2", "C": "3", "D": "Error"},
        "answer": "B",
        "marks": 1,
    },
    {
        "text": "Which symbol starts a comment in Python?",
        "options": {"A": "//", "B": "/*", "C": "#", "D": "--"},
        "answer": "C",
        "marks": 2,
    },
    {
        "text": "What does range(3) produce?",
        "options": {"A": "1, 2, 3", "B": "0, 1, 2", "C": "0, 1, 2, 3", "D": "3"},
        "answer": "B",
        "marks": 2,
    },
]


def show_menu():
    print("\n=== Quiz Management System ===")
    print("1. Start new quiz")
    print("2. View questions")
    print("3. Show last result")
    print("4. Review answers")
    print("5. Show history")
    print("6. Exit")


def print_question(question, number=None):
    prefix = f"Q{number}. " if number else ""
    print(f"\n{prefix}{question['text']}  [{question['marks']} mark(s)]")
    for letter, option in question["options"].items():
        print(f"   {letter}) {option}")


def view_questions():
    print("\n--- All Questions ---")
    for number, question in enumerate(QUESTIONS, start=1):
        print_question(question, number)
        print(f"   Correct answer: {question['answer']}")


def get_valid_choice(valid_letters):
    while True:
        choice = input("Your answer: ").strip().upper()
        if choice in valid_letters:
            return choice
        print(f"Invalid input. Choose one of: {', '.join(valid_letters)}")


def run_quiz():
    asked = random.sample(QUESTIONS, k=len(QUESTIONS))
    user_answers = []
    print("\n--- Quiz Started ---")
    for number, question in enumerate(asked, start=1):
        print_question(question, number)
        user_answers.append(get_valid_choice(list(question["options"])))
    return asked, user_answers


def calculate_result(asked, user_answers):
    correct = 0
    score = 0
    total_marks = 0
    for question, given in zip(asked, user_answers):
        total_marks += question["marks"]
        if given == question["answer"]:
            correct += 1
            score += question["marks"]
    percentage = score / total_marks * 100
    return {
        "questions": asked,
        "answers": user_answers,
        "correct": correct,
        "wrong": len(asked) - correct,
        "score": score,
        "total_marks": total_marks,
        "percentage": percentage,
        "status": "PASS" if percentage >= PASS_PERCENTAGE else "FAIL",
    }


def show_result(result):
    print("\n--- Result ---")
    print(f"Correct answers : {result['correct']}")
    print(f"Wrong answers   : {result['wrong']}")
    print(f"Score           : {result['score']} / {result['total_marks']}")
    print(f"Percentage      : {result['percentage']:.1f}%")
    print(f"Status          : {result['status']}")


def review_answers(result):
    print("\n--- Review ---")
    for number, (question, given) in enumerate(
        zip(result["questions"], result["answers"]), start=1
    ):
        correct = question["answer"]
        mark = "✔ Correct" if given == correct else "✘ Wrong"
        print(f"\nQ{number}. {question['text']}")
        print(f"   Your answer    : {given}) {question['options'][given]}")
        print(f"   Correct answer : {correct}) {question['options'][correct]}")
        print(f"   {mark}")


def load_history():
    try:
        with open(RESULTS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_result(result):
    history = load_history()
    history.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "correct": result["correct"],
        "wrong": result["wrong"],
        "score": result["score"],
        "total_marks": result["total_marks"],
        "percentage": round(result["percentage"], 1),
        "status": result["status"],
    })
    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)


def show_history():
    history = load_history()
    if not history:
        print("\nNo saved results yet.")
        return
    print("\n--- History ---")
    for number, item in enumerate(history, start=1):
        print(f"{number}. {item['date']} | {item['score']}/{item['total_marks']} "
              f"| {item['percentage']}% | {item['status']}")


def main():
    last_result = None
    while True:
        show_menu()
        choice = input("Choose (1-6): ").strip()
        if choice == "1":
            asked, answers = run_quiz()
            last_result = calculate_result(asked, answers)
            show_result(last_result)
            save_result(last_result)
        elif choice == "2":
            view_questions()
        elif choice in ("3", "4"):
            if last_result is None:
                print("\nNo quiz taken yet. Start a new quiz first.")
            elif choice == "3":
                show_result(last_result)
            else:
                review_answers(last_result)
        elif choice == "5":
            show_history()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, enter a number from 1 to 6.")


if __name__ == "__main__":
    main()