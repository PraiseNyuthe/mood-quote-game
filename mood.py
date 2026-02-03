import random

# Dictionary of moods and quotes
mood_quotes = {
    "tired": [
        "Rest is not quitting, it is refueling.",
        "Even machines need downtime.",
        "Pause. Breathe. Continue."
    ],
    "sad": [
        "This feeling will pass.",
        "You are allowed to feel, not to give up.",
        "Storms make roots stronger."
    ],
    "motivated": [
        "Start now. Momentum comes later.",
        "Small steps still move you forward.",
        "Discipline beats motivation."
    ],
    "angry": [
        "Respond, don’t react.",
        "Your peace is more powerful than your anger.",
        "Anger fades, consequences remain."
    ]
}

# Ask user for mood
mood = input("How are you feeling today? (tired, sad, motivated, angry): ").lower()

# Check if mood exists
if mood in mood_quotes:
    quote = random.choice(mood_quotes[mood])
    print("\n💬 Quote for you:")
    print(quote)
else:
    print("\nSorry, I don't have quotes for that mood yet.")
    print("Try: tired, sad, motivated, or angry.")
