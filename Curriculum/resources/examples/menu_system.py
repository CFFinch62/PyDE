# ============================================================================
# MENU SYSTEM
# ============================================================================
# This program demonstrates control structures and program flow
# Shows: IF-THEN-ELSE, functions, user interface design
# ============================================================================

def main():
    print("=== Menu System ===")
    print()

    while True:
        show_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
            
            if choice == 1:
                personal_info()
            elif choice == 2:
                temperature_converter()
            elif choice == 3:
                math_quiz()
            elif choice == 4:
                display_help()
            elif choice == 5:
                print("Thank you for using the Menu System!")
                break
            else:
                print("Invalid choice! Please enter 1-5.")
                print()
                
        except ValueError:
            print("Invalid choice! Please enter 1-5.")
            print()

def show_menu():
    print("=== Main Menu ===")
    print("1. Personal Information")
    print("2. Temperature Converter")
    print("3. Simple Math Quiz")
    print("4. Display Help")
    print("5. Exit")

def personal_info():
    print()
    print("=== Personal Information ===")
    
    name = input("Enter your name: ")
    
    try:
        age = int(input("Enter your age: "))
        
        if age < 0:
            print("Invalid age entered!")
        else:
            print(f"Hello {name}!")
            print(f"You are {age} years old.")

            if age < 18:
                print("You are a minor.")
            elif age < 65:
                print("You are an adult.")
            else:
                print("You are a senior citizen.")
    except ValueError:
        print("Invalid age entered!")

def temperature_converter():
    print()
    print("=== Temperature Converter ===")
    
    try:
        temp = float(input("Enter temperature: "))
        unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").upper()

        if unit == "C":
            converted = (temp * 9 / 5) + 32
            print(f"{temp:.1f}°C = {converted:.2f}°F")
        elif unit == "F":
            converted = (temp - 32) * 5 / 9
            print(f"{temp:.1f}°F = {converted:.2f}°C")
        else:
            print("Invalid unit! Use C or F.")
    except ValueError:
        print("Invalid temperature!")

def math_quiz():
    print()
    print("=== Math Quiz ===")
    
    import random
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    answer = num1 + num2

    try:
        user_answer = int(input(f"What is {num1} + {num2}? "))
        
        if user_answer == answer:
            print("Correct! Well done!")
        else:
            print(f"Incorrect. The answer is {answer}")
    except ValueError:
        print("Invalid answer!")

def display_help():
    print()
    print("=== Help ===")
    print("This menu system demonstrates:")
    print("- Control structures for menu selection")
    print("- Function calls for modular code")
    print("- Input validation and error handling")
    print("- User interface design")
    print()
    print("Each menu option performs a different function:")
    print("1. Collects and displays personal information")
    print("2. Converts temperatures between units")
    print("3. Presents a simple math quiz")
    print("4. Shows this help information")
    print("5. Exits the program")

if __name__ == "__main__":
    main()

# ============================================================================
# EXPECTED OUTPUT:
# === Menu System ===
#
# === Main Menu ===
# 1. Personal Information
# 2. Temperature Converter
# 3. Simple Math Quiz
# 4. Display Help
# 5. Exit
# Enter your choice (1-5): 1
#
# === Personal Information ===
# Enter your name: John
# Enter your age: 25
# Hello John!
# You are 25 years old.
# You are an adult.
#
# === Main Menu ===
# 1. Personal Information
# 2. Temperature Converter
# 3. Simple Math Quiz
# 4. Display Help
# 5. Exit
# Enter your choice (1-5): 5
# Thank you for using the Menu System!
# ============================================================================ 