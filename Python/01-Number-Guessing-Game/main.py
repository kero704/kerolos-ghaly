import random

def play_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("I'm thinking of a number between 1 and 100.")

    while True:
        raw = input("Your guess (or q to quit): ").strip()
        if raw.lower() == "q":
            print(f"The number was {secret}.")
            return
        if not raw.isdigit():
            print("Please enter a whole number.")
            continue

        guess = int(raw)
        if not 1 <= guess <= 100:
            print("Choose a number from 1 to 100.")
            continue

        attempts += 1
        if guess < secret:
            print("Too low. Try again.")
        elif guess > secret:
            print("Too high. Try again.")
        else:
            print(f"Correct! You won in {attempts} attempts.")
            return

if __name__ == "__main__":
    play_game()
