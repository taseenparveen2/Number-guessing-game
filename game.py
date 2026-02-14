import random

secret = random.randint(1,100)
attempts = 0

while True:
    guess = int(input("Enter your guess (1-100): "))
    attempts += 1

    if guess == secret:
        print("🎉You won!")
        print("Attempts:", attempts)
        break
    elif guess > secret:
        print("📈Too high")
    else:
        print("Too low!")