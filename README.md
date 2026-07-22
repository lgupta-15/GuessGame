# Guessing Game 🎮

A fun and interactive number guessing game built in Python. The program generates a random number and challenges you to guess it within a certain range!

## Features ✨

- **Random Number Generation**: Generates a random number between 1 and 100
- **Interactive Gameplay**: Real-time feedback on whether your guess is too high or too low
- **Attempt Counter**: Tracks the number of attempts it takes to win
- **Input Validation**: Ensures user input is valid and within the correct range
- **Replay Option**: Play multiple rounds without restarting the program
- **User-Friendly Interface**: Clear prompts and celebratory messages

## How to Play 🕹️

1. **Run the program**:
   ```bash
   python guess_game.py
   ```

2. **Follow the prompts**:
   - The game will ask you to guess a number between 1 and 100
   - Enter your guess when prompted
   - The game will tell you if your guess is too high or too low

3. **Win the game**:
   - Continue guessing until you find the correct number
   - The game will display the number of attempts it took you to win

4. **Play again**:
   - After winning, you can choose to play another round or exit

## Example Gameplay 📋

```
==================================================
     Welcome to the Guessing Game!
==================================================

I'm thinking of a number between 1 and 100.
Can you guess what it is?

Enter your guess: 50
Too low! Try a higher number.

Enter your guess: 75
Too high! Try a lower number.

Enter your guess: 62
Too low! Try a higher number.

Enter your guess: 68
🎉 Congratulations! You guessed it right!
The number was: 68
It took you 4 attempt(s) to win the game!
==================================================

Do you want to play again? (yes/no): no

Thanks for playing! Goodbye! 👋
```

## Requirements 📋

- Python 3.x

## Installation 💻

1. Clone the repository:
   ```bash
   git clone https://github.com/lgupta-15/GuessGame.git
   ```

2. Navigate to the directory:
   ```bash
   cd GuessGame
   ```

3. Run the game:
   ```bash
   python guess_game.py
   ```

## Game Rules 📝

- The secret number is between 1 and 100 (inclusive)
- You receive feedback after each guess:
  - "Too low!" means your guess is smaller than the secret number
  - "Too high!" means your guess is larger than the secret number
  - "Congratulations!" means you guessed correctly
- Invalid inputs (non-numbers or numbers outside the range) don't count as attempts
- The game continues until you guess the correct number
- You can play as many rounds as you want

## Tips & Strategies 💡

- Start with 50 to divide the range in half (binary search approach)
- Use the feedback to narrow down your search range
- Keep track of numbers you've already guessed
- A good strategy can typically win in 5-7 attempts

## License 📄

This project is open source and available under the MIT License.

## Author 👤

Created by [lgupta-15](https://github.com/lgupta-15)

---

Enjoy the game and have fun! 🎉
