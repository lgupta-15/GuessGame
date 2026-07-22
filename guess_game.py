import random

def play_game():
    """
    Main function to play the guessing game.
    Generates a random number and challenges the user to guess it.
    """
    print("=" * 50)
    print("     Welcome to the Guessing Game!")
    print("=" * 50)
    print()
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False
    
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?\n")
    
    while not guessed:
        try:
            # Get user input
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            # Validate input range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.\n")
                attempts -= 1  # Don't count invalid attempts
                continue
            
            # Compare guess to secret number
            if guess < secret_number:
                print("Too low! Try a higher number.\n")
            elif guess > secret_number:
                print("Too high! Try a lower number.\n")
            else:
                guessed = True
                print()
                print("=" * 50)
                print("🎉 Congratulations! You guessed it right!")
                print(f"The number was: {secret_number}")
                print(f"It took you {attempts} attempt(s) to win the game!")
                print("=" * 50)
        
        except ValueError:
            print("Invalid input! Please enter a valid number.\n")
            attempts -= 1  # Don't count invalid attempts

def main():
    """
    Main function to handle multiple game rounds.
    """
    play_again = True
    
    while play_again:
        play_game()
        print()
        response = input("Do you want to play again? (yes/no): ").lower().strip()
        if response not in ['yes', 'y']:
            play_again = False
            print("\nThanks for playing! Goodbye! 👋")

if __name__ == "__main__":
    main()
