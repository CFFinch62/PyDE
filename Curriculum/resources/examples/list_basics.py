# ============================================================================
# LIST BASICS
# ============================================================================
# This program demonstrates basic list operations
# Shows: List declaration, initialization, access, modification, slicing
# ============================================================================

def main():
    print("=== List Basics Demonstration ===")

    # Initialize lists
    numbers = []
    names = []
    scores = []

    # Initialize number list
    print()
    print("1. Number List Operations:")
    for i in range(1, 11):
        numbers.append(i * 2)

    print("List initialized with even numbers:", numbers)

    # Modify specific elements
    numbers[2] = 99  # Index 2 is the third element
    numbers[6] += 10
    print("After modifications:", numbers)

    # Initialize string list
    print()
    print("2. String List Operations:")
    names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]

    print("Names list:")
    for i, name in enumerate(names, 1):
        print(f"Position {i}: {name}")

    # String concatenation
    print(f"First and last names combined: {names[0]} and {names[-1]}")

    # Initialize real number list
    print()
    print("3. Real Number List Operations:")
    for i in range(1, 9):
        scores.append(60.0 + (i * 5.0))  # Simulate random scores 60-100

    print("Scores:")
    for i, score in enumerate(scores, 1):
        print(f"Student {i}: {score:.1f}")

    # List statistics
    total = sum(scores)
    max_score = max(scores)
    min_score = min(scores)
    average = total / len(scores)

    print()
    print("Score Statistics:")
    print(f"Average: {average:.2f}")
    print(f"Highest: {max_score:.1f}")
    print(f"Lowest: {min_score:.1f}")
    print(f"Range: {max_score - min_score:.1f}")

    # List copying
    print()
    print("4. List Copying:")
    copy = numbers.copy()

    print("Copying numbers list to copy list:", numbers)
    print("Copied list:", copy)

    # List reversal
    print()
    print("5. List Reversal:")
    reversed_list = numbers[::-1]

    print("Original list:", numbers)
    print("Reversed list:", reversed_list)

    # List searching
    print()
    print("6. List Searching:")
    search_value = 99
    try:
        position = numbers.index(search_value)
        print(f"Value {search_value} found at position {position + 1}")
    except ValueError:
        print(f"Value {search_value} not found in list")

    # List operations with list comprehensions
    print()
    print("7. List Comprehension Operations:")
    
    # Filter even numbers
    even_numbers = [x for x in numbers if x % 2 == 0]
    print("Even numbers:", even_numbers)

    # Map to double values
    doubled = [x * 2 for x in numbers]
    print("Doubled values:", doubled)

    # Count elements
    print(f"Total elements in numbers list: {len(numbers)}")
    print(f"Even numbers count: {len(even_numbers)}")

    # List slicing
    print()
    print("8. List Slicing:")
    print(f"First 5 elements: {numbers[:5]}")
    print(f"Last 5 elements: {numbers[-5:]}")
    print(f"Middle elements (3-7): {numbers[2:7]}")
    print(f"Every other element: {numbers[::2]}")

    # List methods demonstration
    print()
    print("9. List Methods:")
    
    # Append
    numbers.append(100)
    print(f"After append: {numbers}")
    
    # Insert
    numbers.insert(3, 50)
    print(f"After insert at index 3: {numbers}")
    
    # Remove
    if 50 in numbers:
        numbers.remove(50)
        print(f"After remove 50: {numbers}")
    
    # Pop
    popped = numbers.pop()
    print(f"Popped value: {popped}")
    print(f"After pop: {numbers}")
    
    # Sort
    numbers.sort()
    print(f"After sort: {numbers}")
    
    # Reverse
    numbers.reverse()
    print(f"After reverse: {numbers}")

    print()
    print("List basics demonstration complete!")

if __name__ == "__main__":
    main()

# ============================================================================
# EXPECTED OUTPUT:
# === List Basics Demonstration ===
#
# 1. Number List Operations:
# List initialized with even numbers: [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
# After modifications: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20]
#
# 2. String List Operations:
# Names list:
# Position 1: Alice
# Position 2: Bob
# Position 3: Charlie
# Position 4: Diana
# Position 5: Eve
# First and last names combined: Alice and Eve
#
# 3. Real Number List Operations:
# Scores:
# Student 1: 65.0
# Student 2: 70.0
# Student 3: 75.0
# Student 4: 80.0
# Student 5: 85.0
# Student 6: 90.0
# Student 7: 95.0
# Student 8: 100.0
#
# Score Statistics:
# Average: 82.50
# Highest: 100.0
# Lowest: 65.0
# Range: 35.0
#
# 4. List Copying:
# Copying numbers list to copy list: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20]
# Copied list: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20]
#
# 5. List Reversal:
# Original list: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20]
# Reversed list: [20, 18, 16, 24, 12, 10, 8, 99, 4, 2]
#
# 6. List Searching:
# Value 99 found at position 3
#
# 7. List Comprehension Operations:
# Even numbers: [2, 4, 8, 10, 12, 24, 16, 18, 20]
# Doubled values: [4, 8, 198, 16, 20, 24, 48, 32, 36, 40]
# Total elements in numbers list: 10
# Even numbers count: 9
#
# 8. List Slicing:
# First 5 elements: [2, 4, 99, 8, 10]
# Last 5 elements: [12, 24, 16, 18, 20]
# Middle elements (3-7): [99, 8, 10, 12, 24]
# Every other element: [2, 99, 10, 24, 18]
#
# 9. List Methods:
# After append: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20, 100]
# After insert at index 3: [2, 4, 99, 50, 8, 10, 12, 24, 16, 18, 20, 100]
# After remove 50: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20, 100]
# Popped value: 100
# After pop: [2, 4, 99, 8, 10, 12, 24, 16, 18, 20]
# After sort: [2, 4, 8, 10, 12, 16, 18, 20, 24, 99]
# After reverse: [99, 24, 20, 18, 16, 12, 10, 8, 4, 2]
#
# List basics demonstration complete!
# ============================================================================ 