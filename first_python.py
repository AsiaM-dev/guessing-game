secret_number = 7
guess = int(input("Enter a number:"))

while guess != secret_number:
    if guess > secret_number:
          print("That's too high, Try again")


    elif guess < secret_number:
          print("That's too low")


    guess = int(input("Try again: "))


print("Congratulations! You've guessed the secret number!")