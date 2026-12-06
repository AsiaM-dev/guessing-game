secret_number = 7
guesses = 0

guess = int(input("Enter a number: "))
guesses = guesses + 1

while guess != secret_number: 
 if guess > secret_number:
     print("That's too high")
 elif guess < secret_number:
      print("That's too low")

 guess = int(input("Try again:"))  
 guesses = guesses + 1

print(f"Congratulations! You've guessed the secret number after {guesses} guesses!")