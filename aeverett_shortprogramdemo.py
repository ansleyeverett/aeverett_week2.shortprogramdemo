import random

def show_quote():
    quotes = [
        "Believe you can and you're halfway there.",
        "Keep going. Everything you need will come to you at the perfect time.",
        "You are capable of amazing things.",
        "The harder you work for something, the greater you'll feel when you achieve it.",
        "Don’t watch the clock; do what it does. Keep going."
    ]
    return random.choice(quotes)

print("🌟 Welcome to the Daily Motivation App! 🌟")

while True:
    answer = input("\nWould you like to see a motivational quote? (yes/no): ").lower()
    if answer == "yes":
        print(f"\n✨ {show_quote()} ✨")
    elif answer == "no":
        print("No problem! Have an amazing day!")
        break
    else:
        print("Please type 'yes' or 'no'.")
