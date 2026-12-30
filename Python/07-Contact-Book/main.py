import json
from pathlib import Path

DATA = Path(__file__).with_name("contacts.json")

def load():
    if not DATA.exists(): return []
    try: return json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError): return []

def save(contacts): DATA.write_text(json.dumps(contacts, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    contacts = load()
    while True:
        print("\n1 Add  2 Search  3 List  4 Delete  5 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            name, phone, email = (input(label).strip() for label in ("Name: ", "Phone: ", "Email: "))
            if name and phone:
                contacts.append({"name": name, "phone": phone, "email": email}); save(contacts)
        elif choice == "2":
            term = input("Search name or phone: ").casefold()
            matches = [c for c in contacts if term in c["name"].casefold() or term in c["phone"].casefold()]
            for c in matches: print(c)
            if not matches: print("No matching contact.")
        elif choice == "3":
            for c in contacts: print(f'{c["name"]} | {c["phone"]} | {c["email"]}')
            if not contacts: print("No contacts saved.")
        elif choice == "4":
            name = input("Exact name to delete: ").casefold()
            updated = [c for c in contacts if c["name"].casefold() != name]
            if len(updated) == len(contacts): print("Contact not found.")
            else: contacts = updated; save(contacts); print("Deleted.")
        elif choice == "5": break
        else: print("Invalid option.")

if __name__ == "__main__": main()
