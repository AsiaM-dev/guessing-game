secret_number = 7
guesses = 0

guess = int(input("Enter a number: "))
guesses = guesses + 1

while guess != secret_number and guesses < 5: 
 if guess > secret_number:
     print("That's too high")
 elif guess < secret_number:
      print("That's too low")

 guess = int(input("Try again:"))  
 guesses = guesses + 1

if guess == secret_number:
 print(f"Congratulations! You've guessed the secret number after {guesses} guesses!")

else:
   print("Sorry, you ran out of tries.")
   print("The secret number was", secret_number)