# First Python Number Guessing Game Version 4

A command-Line guessing game with a secret number written in Python. Players try to guess the secret number while receiving real-time directional feedback until they guess correctly.

## Features
- An added feature: The player can choose a level of difficulty, based on their chosen mode, displays the number of guesses they get.
- An added feature: The player now gets only 5 attempts at guessing the secret number. While loop has an "and" change/update into it to publish that guesses are less than 5.
- Guess Counter: Tracks how many attempts the player takes and displays the final count at the end.
- Interactive Loop: Continuously prompts the player for guesses until they successfuly match it with the secret number.
- Directional Hints: Lets the user know whether each one of their guesses is "Too High" or "Too Low" to help them out a bit.
- Iteractive Development: Contains different versions which each consist of updated changes like choosing a difficulty level, giving the player a limit of only 5 attempts,etc

## How to run
1. Make sure Python 3 is installed on your computer.
2. Clone or download this respository and open your terminal in the project folder.
3. Run the game:
   ```bash
   python first_python.py
   ```

## Example Gameplay
```text
Choose a difficulty: 3
You can only take 3 guesses
Enter a number: 1
That's too low
Try again: 2
That's too low
Try again: 3
Sorry, you ran out of tries.
The secret number was 7
```
## Version History
- Version 1: While loop with 'if/elif' comparisons and user input prompts.
- Versions 2 : Added guess counter to track and display the total attempts by the player.
- Versions 3: An added feature of only 5 attempts.
- Version 4 : Choose a difficulty level