import random

print("=" * 40)
print("     NUMBER GUESSING GAME 🎯")
print("=" * 40)

# Generate random number between 1 and 100
number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("\nGuess a number between 1 and 100: "))
    attempts += 1

    if guess < number:
        print("📉 Too low! Try again.")
    elif guess > number:
        print("📈 Too high! Try again.")
    else:
        print(f"🎉 Correct! You guessed it in {attempts} attempts.")
        break

print("\nThanks for playing! 🚀")