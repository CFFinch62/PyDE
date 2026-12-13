# ============================================================================
# DATA PROCESSING
# ============================================================================
# This program demonstrates while loops and data validation
# Shows: While loops, data validation, user input processing, error handling
# ============================================================================

def main():
    print("=== Data Processing System ===")
    print("This program demonstrates data processing with while loops")
    print()
    
    # Demonstrate different data processing scenarios
    demonstrate_number_processing()
    demonstrate_string_processing()
    demonstrate_list_processing()
    demonstrate_file_processing_simulation()
    
    print("Data processing demonstration complete!")

def demonstrate_number_processing():
    """Demonstrate number processing with while loops"""
    print("=== Number Processing ===")
    
    # Collect numbers until user enters 'done'
    numbers = []
    print("Enter numbers (type 'done' to finish):")
    
    while True:
        user_input = input("Enter a number: ").strip()
        
        if user_input.lower() == 'done':
            break
        
        try:
            number = float(user_input)
            numbers.append(number)
            print(f"Added: {number}")
        except ValueError:
            print("Invalid input! Please enter a valid number or 'done'.")
    
    if numbers:
        print(f"\nCollected {len(numbers)} numbers: {numbers}")
        
        # Calculate statistics
        total = sum(numbers)
        average = total / len(numbers)
        maximum = max(numbers)
        minimum = min(numbers)
        
        print(f"Total: {total}")
        print(f"Average: {average:.2f}")
        print(f"Maximum: {maximum}")
        print(f"Minimum: {minimum}")
    else:
        print("No numbers were entered.")

def demonstrate_string_processing():
    """Demonstrate string processing with while loops"""
    print("\n=== String Processing ===")
    
    # Process strings until user enters 'quit'
    strings = []
    print("Enter strings (type 'quit' to finish):")
    
    while True:
        user_input = input("Enter a string: ").strip()
        
        if user_input.lower() == 'quit':
            break
        
        if user_input:  # Non-empty string
            strings.append(user_input)
            print(f"Added: '{user_input}'")
        else:
            print("Empty string ignored.")
    
    if strings:
        print(f"\nCollected {len(strings)} strings:")
        for i, s in enumerate(strings, 1):
            print(f"{i}. '{s}' (length: {len(s)})")
        
        # Find longest and shortest strings
        longest = max(strings, key=len)
        shortest = min(strings, key=len)
        
        print(f"\nLongest string: '{longest}' ({len(longest)} characters)")
        print(f"Shortest string: '{shortest}' ({len(shortest)} characters)")
        
        # Count vowels in each string
        print("\nVowel counts:")
        vowels = 'aeiouAEIOU'
        for s in strings:
            vowel_count = sum(1 for char in s if char in vowels)
            print(f"'{s}': {vowel_count} vowels")
    else:
        print("No strings were entered.")

def demonstrate_list_processing():
    """Demonstrate list processing with while loops"""
    print("\n=== List Processing ===")
    
    # Create a list of random numbers
    import random
    numbers = [random.randint(1, 100) for _ in range(10)]
    print(f"Original list: {numbers}")
    
    # Process list with while loop
    i = 0
    even_numbers = []
    odd_numbers = []
    
    while i < len(numbers):
        if numbers[i] % 2 == 0:
            even_numbers.append(numbers[i])
        else:
            odd_numbers.append(numbers[i])
        i += 1
    
    print(f"Even numbers: {even_numbers}")
    print(f"Odd numbers: {odd_numbers}")
    
    # Find numbers greater than average
    average = sum(numbers) / len(numbers)
    above_average = []
    i = 0
    
    while i < len(numbers):
        if numbers[i] > average:
            above_average.append(numbers[i])
        i += 1
    
    print(f"Numbers above average ({average:.1f}): {above_average}")
    
    # Remove duplicates using while loop
    unique_numbers = []
    i = 0
    
    while i < len(numbers):
        if numbers[i] not in unique_numbers:
            unique_numbers.append(numbers[i])
        i += 1
    
    print(f"Unique numbers: {unique_numbers}")

def demonstrate_file_processing_simulation():
    """Simulate file processing with while loops"""
    print("\n=== File Processing Simulation ===")
    
    # Simulate reading lines from a file
    simulated_file_lines = [
        "John,25,Engineer",
        "Alice,30,Designer",
        "Bob,28,Developer",
        "Carol,35,Manager",
        "David,22,Intern",
        "Eve,40,Director"
    ]
    
    print("Processing simulated file data...")
    
    # Process each line
    line_number = 0
    total_age = 0
    professions = {}
    
    while line_number < len(simulated_file_lines):
        line = simulated_file_lines[line_number]
        
        try:
            # Parse CSV-like data
            parts = line.split(',')
            if len(parts) == 3:
                name, age_str, profession = parts
                age = int(age_str)
                
                total_age += age
                
                if profession in professions:
                    professions[profession] += 1
                else:
                    professions[profession] = 1
                
                print(f"Line {line_number + 1}: {name} ({age} years old, {profession})")
            else:
                print(f"Line {line_number + 1}: Invalid format - {line}")
        
        except ValueError:
            print(f"Line {line_number + 1}: Invalid age format - {line}")
        
        line_number += 1
    
    # Calculate statistics
    if line_number > 0:
        average_age = total_age / line_number
        print(f"\nStatistics:")
        print(f"Total people: {line_number}")
        print(f"Average age: {average_age:.1f}")
        print(f"Professions:")
        for profession, count in professions.items():
            print(f"  {profession}: {count}")

def demonstrate_data_validation():
    """Demonstrate comprehensive data validation"""
    print("\n=== Data Validation ===")
    
    # Validate email addresses
    emails = [
        "user@example.com",
        "invalid-email",
        "user@domain",
        "user.name@domain.co.uk",
        "@domain.com",
        "user@.com"
    ]
    
    print("Email validation:")
    for email in emails:
        if is_valid_email(email):
            print(f"✓ {email} is valid")
        else:
            print(f"✗ {email} is invalid")
    
    # Validate phone numbers
    phones = [
        "123-456-7890",
        "1234567890",
        "123-45-6789",
        "abc-def-ghij",
        "(123) 456-7890"
    ]
    
    print("\nPhone number validation:")
    for phone in phones:
        if is_valid_phone(phone):
            print(f"✓ {phone} is valid")
        else:
            print(f"✗ {phone} is invalid")

def is_valid_email(email):
    """Check if email is valid"""
    if not email or '@' not in email:
        return False
    
    parts = email.split('@')
    if len(parts) != 2:
        return False
    
    local, domain = parts
    if not local or not domain:
        return False
    
    if '.' not in domain:
        return False
    
    return True

def is_valid_phone(phone):
    """Check if phone number is valid"""
    # Remove all non-digit characters
    digits = ''.join(char for char in phone if char.isdigit())
    
    # Check if we have exactly 10 digits
    if len(digits) != 10:
        return False
    
    # Check if the phone number contains only valid separators
    separators = ''.join(char for char in phone if not char.isdigit())
    valid_separators = '()- .'
    
    for sep in separators:
        if sep not in valid_separators:
            return False
    
    return True

if __name__ == "__main__":
    main()
    print()
    demonstrate_data_validation()

# ============================================================================
# EXPECTED OUTPUT:
# === Data Processing System ===
# This program demonstrates data processing with while loops
#
# === Number Processing ===
# Enter numbers (type 'done' to finish):
# Enter a number: 10
# Added: 10.0
# Enter a number: 25.5
# Added: 25.5
# Enter a number: 7
# Added: 7.0
# Enter a number: abc
# Invalid input! Please enter a valid number or 'done'.
# Enter a number: done
#
# Collected 3 numbers: [10.0, 25.5, 7.0]
# Total: 42.5
# Average: 14.17
# Maximum: 25.5
# Minimum: 7.0
#
# === String Processing ===
# Enter strings (type 'quit' to finish):
# Enter a string: Hello
# Added: 'Hello'
# Enter a string: World
# Added: 'World'
# Enter a string: Python
# Added: 'Python'
# Enter a string: 
# Empty string ignored.
# Enter a string: quit
#
# Collected 3 strings:
# 1. 'Hello' (length: 5)
# 2. 'World' (length: 5)
# 3. 'Python' (length: 6)
#
# Longest string: 'Python' (6 characters)
# Shortest string: 'Hello' (5 characters)
#
# Vowel counts:
# 'Hello': 2 vowels
# 'World': 1 vowels
# 'Python': 1 vowels
#
# === List Processing ===
# Original list: [45, 23, 67, 12, 89, 34, 56, 78, 91, 15]
# Even numbers: [12, 34, 56, 78]
# Odd numbers: [45, 23, 67, 89, 91, 15]
# Numbers above average (51.0): [67, 89, 56, 78, 91]
# Unique numbers: [45, 23, 67, 12, 89, 34, 56, 78, 91, 15]
#
# === File Processing Simulation ===
# Processing simulated file data...
# Line 1: John (25 years old, Engineer)
# Line 2: Alice (30 years old, Designer)
# Line 3: Bob (28 years old, Developer)
# Line 4: Carol (35 years old, Manager)
# Line 5: David (22 years old, Intern)
# Line 6: Eve (40 years old, Director)
#
# Statistics:
# Total people: 6
# Average age: 30.0
# Professions:
#   Engineer: 1
#   Designer: 1
#   Developer: 1
#   Manager: 1
#   Intern: 1
#   Director: 1
#
# Data processing demonstration complete!
#
# === Data Validation ===
# Email validation:
# ✓ user@example.com is valid
# ✗ invalid-email is invalid
# ✗ user@domain is invalid
# ✓ user.name@domain.co.uk is valid
# ✗ @domain.com is invalid
# ✗ user@.com is invalid
#
# Phone number validation:
# ✓ 123-456-7890 is valid
# ✓ 1234567890 is valid
# ✗ 123-45-6789 is invalid
# ✗ abc-def-ghij is invalid
# ✓ (123) 456-7890 is valid
# ============================================================================ 