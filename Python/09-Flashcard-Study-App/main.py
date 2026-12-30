import json
import random
from pathlib import Path

FILE = Path(__file__).with_name("flashcards.json")
DEFAULT = [
    {"question": "What keyword creates a function in Python?", "answer": "def"},
    {"question": "Which HTML tag creates a link?", "answer": "<a>"},
    {"question": "What does CSS stand for?", "answer": "Cascading Style Sheets"},
]

def load_cards():
    if not FILE.exists(): return DEFAULT.copy()
    try: return json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError): return DEFAULT.copy()

def main():
    cards = load_cards()
    while True:
        print("\n1 Study  2 Add card  3 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            deck = cards.copy(); random.shuffle(deck); correct = 0
            for card in deck:
                input(f'Q: {card["question"]}\nPress Enter to reveal answer… ')
                print("A:", card["answer"])
                if input("Did you know it? (y/n): ").lower() == "y": correct += 1
            print(f"Self-score: {correct}/{len(deck)}")
        elif choice == "2":
            q, a = input("Question: ").strip(), input("Answer: ").strip()
            if q and a:
                cards.append({"question": q, "answer": a})
                FILE.write_text(json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8")
        elif choice == "3": break
        else: print("Invalid option.")

if __name__ == "__main__": main()
