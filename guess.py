import random
def play_game():
    name = input("Enter your name: ")
    number = random.randint(1, 200)
    print(f"\nHello {name}!")
    print("I am thinking of a number between 1 and 200.")
    print("You have 6 chances to guess it.\n")
    for attempt in range(1, 7):
        try:
            guess = int(input(f"Attempt {attempt}: "))
            if not 1 <= guess <= 200:
                print("Please enter a number between 1 and 200.")
                continue
            if guess == number:
                print(f"\nCongratulations {name}! You guessed the number in {attempt} attempts.")
                return
            print("Too low!" if guess < number else "Too high!")
        except ValueError:
            print("Please enter a valid number.")
    print(f"\nGame Over! The number was {number}.")
while True:
    play_game()
    again = input("\nPlay again? (y/n): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break