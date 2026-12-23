import random


def main():
    number = random.randint(1, 10)

    while True:
        try:
            guess = int(input("Guess a number between 1 and 10: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 10:
            print("Your guess must be between 1 and 10.")
        elif guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print("Correct!")
            break


if __name__ == "__main__":
    main()
