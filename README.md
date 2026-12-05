# FirstPython Number Guessing Game 

A command-Line guessing game with a secret number written in Python. Players try to guess the secret number while receiving real-time directional feedback until they guess correctly.

## Features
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
That's too high, Try again
Try again: 4
That's too low
Try again: 7
Congratulations! You've guessed the secret number!
```
## Version History
- Version 1: While loop with 'if/elif' comparisons and user input prompts.
- Versions 2-4 : (Upcoming): Adding difficulty levels, counting the number of guesses, Max. of only 5 attempts