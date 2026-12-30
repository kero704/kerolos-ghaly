QUESTIONS = [
    {"question": "What is the result of 5 * 3?", "options": ["8", "15", "20"], "answer": "2"},
    {"question": "Which keyword defines a function in Python?", "options": ["func", "define", "def"], "answer": "3"},
    {"question": "Which type stores True or False?", "options": ["bool", "str", "list"], "answer": "1"},
    {"question": "Which symbol starts a Python comment?", "options": ["//", "#", "/*"], "answer": "2"},
]

def run_quiz():
    score = 0
    print("Welcome to the Python Quiz!")
    for number, item in enumerate(QUESTIONS, start=1):
        print(f"\n{number}. {item['question']}")
        for option_number, option in enumerate(item["options"], start=1):
            print(f"  {option_number}. {option}")
        choice = input("Your answer: ").strip()
        if choice == item["answer"]:
            print("Correct!")
            score += 1
        else:
            correct = item["options"][int(item["answer"]) - 1]
            print(f"Incorrect. The answer is {correct}.")
    print(f"\nFinal score: {score}/{len(QUESTIONS)}")

if __name__ == "__main__":
    run_quiz()
