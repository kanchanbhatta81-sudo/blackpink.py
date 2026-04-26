import random

print("🔤 Welcome to Scrambled Words Game!")

words = [
    "python", "computer", "keyboard", "internet",
    "developer", "program", "gaming", "science",
    "school", "project", "creative", "learning"
]

# pick random word
word = random.choice(words)

# scramble it
scrambled = "".join(random.sample(word, len(word)))

print("\nUnscramble this word:")
print(scrambled)

guess = input("\nYour answer: ").lower()

if guess == word:
    print("🎉 Correct! Well done!")
else:
    print("❌ Wrong! The correct word was:", word)