import random

secret_number = random.randint(1, 10)

for attempt in range(3):

    guess = int(input("Guess a number: "))

    if guess == secret_number:
        print("🎉 You won!")
        break

    elif guess > secret_number:
        print("Too high!")

    else:
        print("Too low!")

else:
    print("You lost!")
    print("The number was", secret_number)