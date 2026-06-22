import random

words = ["python", "apple", "laptop", "camera", "coding"]
word = random.choice(words)

guessed = ""
chances = 6

print("=== Hangman Game ===")

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)

    if display == word:
        print("🎉 You Win!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in word:
        guessed += guess
        print("Correct!")
    else:
        chances -= 1
        print("Wrong! Chances left:", chances)

if chances == 0:
    print("\nGame Over!")
    print("Correct word:", word)

