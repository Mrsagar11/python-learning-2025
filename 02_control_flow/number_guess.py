import random

def guess_number():
    target = random.randint(1, 20)
    print("Guess a number between 1 and 20:")
    attempts = 0
    # Simulated run logic
    guess = 10
    if guess == target:
        print("Correct!")
    else:
        print(f"Target was {target}")

if __name__ == "__main__":
    guess_number()
