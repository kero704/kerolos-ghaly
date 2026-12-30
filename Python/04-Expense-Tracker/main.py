import csv
from pathlib import Path

FILE = Path(__file__).with_name("transactions.csv")
FIELDS = ["description", "amount"]

def load_transactions():
    if not FILE.exists():
        return []
    with FILE.open(newline="", encoding="utf-8") as file:
        return [{"description": row["description"], "amount": float(row["amount"])}
                for row in csv.DictReader(file)]

def save_transactions(items):
    with FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(items)

def show_summary(items):
    income = sum(item["amount"] for item in items if item["amount"] > 0)
    expenses = sum(-item["amount"] for item in items if item["amount"] < 0)
    print(f"Income:   {income:.2f}")
    print(f"Expenses: {expenses:.2f}")
    print(f"Balance:  {income - expenses:.2f}")

def main():
    items = load_transactions()
    while True:
        print("\n1. Add transaction  2. List transactions  3. Summary  4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            description = input("Description: ").strip()
            try:
                amount = float(input("Amount (+ income, - expense): "))
                if not description or amount == 0:
                    raise ValueError
                items.append({"description": description, "amount": amount})
                save_transactions(items)
            except ValueError:
                print("Enter a description and a non-zero number.")
        elif choice == "2":
            for item in items:
                print(f"{item['description']}: {item['amount']:.2f}")
            if not items:
                print("No transactions yet.")
        elif choice == "3":
            show_summary(items)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
