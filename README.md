# First Python Number Guessing Game Version 2

A command-Line guessing game with a secret number written in Python. Players try to guess the secret number while receiving real-time directional feedback until they guess correctly.

## Features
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
Enter a number: 12
That's too high
Try again: 4
That's too low
Try again: 7
Congratulations! You've guessed the secret number after 3 guesses!
```
## Version History
- Version 1: While loop with 'if/elif' comparisons and user input prompts.
- Versions 2 : Added guess counter to track and display the total attempts by the player.
- Versions 3-4 (Upcoming): Adding difficulty levels and a maximum limit of 5 attempts.