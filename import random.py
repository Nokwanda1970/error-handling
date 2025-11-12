import random
try:
    user_guess = int(input("Pick a number from 0 to 10: "))
    if user_guess < 0 or user_guess > 10:
        print("Number must be between 0 and 10.")
    else:
        random_number = random.randint(0, 10)

        print("Random number selected:", random_number)

        if user_guess == random_number:
            print("Correct! You guessed the number.")
        else:
            print("Incorrect guess.")
except ValueError:
    print("Invalid input. Please enter an integer.")