# ============================================================================
# NUMBER GUESSING GAME
# ============================================================================
# This program demonstrates control structures, loops, and random numbers
# Shows: random module, while loops, if-then-else, input validation
# ============================================================================

import random

def main():
    print("=== Number Guessing Game ===")
    print("I'm thinking of a number between 1 and 100.")
    print("You have 10 attempts to guess it.")
    print()

    # Initialize game variables
    max_attempts = 10
    attempts = 0
    game_won = False

    # Generate random number between 1 and 100
    secret_number = random.randint(1, 100)

    while attempts < max_attempts and not game_won:
        attempts += 1
        try:
            guess = int(input(f"Attempt {attempts} of {max_attempts}: "))
            
            # Validate input range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                attempts -= 1  # Don't count invalid attempts
            else:
                # Check guess
                if guess == secret_number:
                    print(f"Congratulations! You guessed it in {attempts} attempts!")
                    game_won = True
                elif guess < secret_number:
                    print("Too low! Try a higher number.")
                else:
                    print("Too high! Try a lower number.")
                
                # Give hint every 3 attempts
                if attempts % 3 == 0 and not game_won:
                    if secret_number % 2 == 0:
                        print("Hint: The number is even.")
                    else:
                        print("Hint: The number is odd.")
            print()
            
        except ValueError:
            print("Please enter a valid number.")
            attempts -= 1  # Don't count invalid attempts
            print()

    if not game_won:
        print(f"Game Over! The number was {secret_number}")

    print("Thanks for playing!")

if __name__ == "__main__":
    main()

# ============================================================================
# EXPECTED OUTPUT:
# === Number Guessing Game ===
# I'm thinking of a number between 1 and 100.
# You have 10 attempts to guess it.
#
# Attempt 1 of 10: 50
# Too high! Try a lower number.
#
# Attempt 2 of 10: 25
# Too low! Try a higher number.
#
# Attempt 3 of 10: 37
# Too low! Try a higher number.
# Hint: The number is even.
#
# Attempt 4 of 10: 42
# Congratulations! You guessed it in 4 attempts!
#
# Thanks for playing!
# ============================================================================ 