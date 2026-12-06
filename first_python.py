secret_number = 7
guesses = 0
EasyMode = 1
NormalMode = 2
HardMode = 3
Mode = int(input("Choose a difficulty:"))

if Mode == 1:
 max_guesses = 10
 print("You have up to 10 guesses")
elif Mode == 2:
   max_guesses = 5
   print("You have up to 5 guesses")
else:
 Mode == 3
 max_guesses = 3
 print("You can only take 3 guesses")

guess = int(input("Enter a number: "))
guesses = guesses + 1

while guess != secret_number and guesses < max_guesses: 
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