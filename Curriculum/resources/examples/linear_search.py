# ============================================================================
# LINEAR SEARCH
# ============================================================================
# This program demonstrates searching algorithms
# Shows: Linear search, list operations, algorithm analysis
# ============================================================================

def main():
    print("=== Linear Search Algorithm ===")
    print("This program demonstrates linear search on a list of numbers")
    print()
    
    # Initialize a list with some numbers
    numbers = [23, 45, 12, 67, 89, 34, 56, 78, 90, 123, 45, 67, 89, 12, 34]
    
    print(f"List: {numbers}")
    print(f"List length: {len(numbers)}")
    print()
    
    # Demonstrate linear search
    while True:
        user_input = input("Enter a number to search for (or 'q' to quit): ").strip()
        
        if user_input.lower() == 'q':
            break
        
        try:
            search_value = int(user_input)
        except ValueError:
            print("Invalid input! Please enter a number or 'q' to quit.")
            print()
            continue
        
        # Perform linear search
        result = linear_search(numbers, search_value)
        
        if result is not None:
            print(f"✓ Found {search_value} at position {result + 1} (index {result})")
            print(f"  Value at position: {numbers[result]}")
        else:
            print(f"✗ {search_value} not found in the list")
        
        # Show all occurrences
        all_positions = linear_search_all(numbers, search_value)
        if len(all_positions) > 1:
            positions_str = ", ".join(str(pos + 1) for pos in all_positions)
            print(f"  All occurrences at positions: [{positions_str}]")
        
        print()
    
    # Demonstrate search statistics
    print("=== Search Statistics ===")
    
    unique_values = set(numbers)
    print(f"Unique values in list: {len(unique_values)}")
    
    duplicates = len(numbers) - len(unique_values)
    print(f"Duplicate values: {duplicates}")
    
    # Find most common value
    from collections import Counter
    frequency = Counter(numbers)
    most_common_value, most_common_count = frequency.most_common(1)[0]
    print(f"Most common value: {most_common_value} (appears {most_common_count} times)")
    
    # Demonstrate search performance
    print()
    print("=== Performance Analysis ===")
    
    import time
    test_values = [23, 90, 999, 45, 12]
    
    for test_value in test_values:
        start_time = time.time()
        result = linear_search(numbers, test_value)
        end_time = time.time()
        duration = (end_time - start_time) * 1000000  # Convert to microseconds
        
        if result is not None:
            print(f"Search for {test_value}: Found at position {result + 1} in {duration:.2f}µs")
        else:
            print(f"Search for {test_value}: Not found in {duration:.2f}µs")
    
    print()
    print("Linear search demonstration complete!")

def linear_search(numbers, target):
    """Perform linear search and return first occurrence index"""
    for index, value in enumerate(numbers):
        if value == target:
            return index
    return None

def linear_search_all(numbers, target):
    """Find all occurrences of target in the list"""
    positions = []
    for index, value in enumerate(numbers):
        if value == target:
            positions.append(index)
    return positions

def demonstrate_search_variations():
    """Demonstrate different search variations"""
    print("\n=== Search Variations ===")
    
    # Test data
    numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    print(f"Test list: {numbers}")
    
    # 1. Search with sentinel
    print("\n1. Linear Search with Sentinel:")
    target = 50
    result = linear_search_with_sentinel(numbers, target)
    if result is not None:
        print(f"   Found {target} at index {result}")
    else:
        print(f"   {target} not found")
    
    # 2. Search with early exit
    print("\n2. Linear Search with Early Exit (for sorted list):")
    sorted_numbers = sorted(numbers)
    print(f"   Sorted list: {sorted_numbers}")
    target = 35
    result = linear_search_early_exit(sorted_numbers, target)
    if result is not None:
        print(f"   Found {target} at index {result}")
    else:
        print(f"   {target} not found")
    
    # 3. Search with custom comparison
    print("\n3. Linear Search with Custom Comparison:")
    words = ["apple", "banana", "cherry", "date", "elderberry"]
    print(f"   Word list: {words}")
    target = "cherry"
    result = linear_search_custom(words, target, lambda x, y: x.lower() == y.lower())
    if result is not None:
        print(f"   Found '{target}' at index {result}")
    else:
        print(f"   '{target}' not found")

def linear_search_with_sentinel(numbers, target):
    """Linear search using sentinel technique"""
    # Add sentinel at the end
    numbers_with_sentinel = numbers + [target]
    i = 0
    
    while numbers_with_sentinel[i] != target:
        i += 1
    
    # Check if we found the target or the sentinel
    if i < len(numbers):
        return i
    else:
        return None

def linear_search_early_exit(numbers, target):
    """Linear search with early exit for sorted lists"""
    for index, value in enumerate(numbers):
        if value == target:
            return index
        elif value > target:  # Early exit for sorted lists
            return None
    return None

def linear_search_custom(items, target, comparison_func):
    """Linear search with custom comparison function"""
    for index, item in enumerate(items):
        if comparison_func(item, target):
            return index
    return None

def demonstrate_search_analysis():
    """Demonstrate analysis of search algorithms"""
    print("\n=== Search Algorithm Analysis ===")
    
    # Compare linear search with other search methods
    import random
    import time
    
    # Generate test data
    test_sizes = [100, 1000, 10000]
    
    for size in test_sizes:
        print(f"\nTesting with {size} elements:")
        
        # Generate random list
        numbers = [random.randint(1, 1000) for _ in range(size)]
        target = random.choice(numbers)  # Target that exists
        
        # Test linear search
        start_time = time.time()
        result = linear_search(numbers, target)
        linear_time = (time.time() - start_time) * 1000000
        
        print(f"  Linear search: {linear_time:.2f}µs")
        
        # Test with sorted list and binary search simulation
        sorted_numbers = sorted(numbers)
        start_time = time.time()
        result = linear_search_early_exit(sorted_numbers, target)
        early_exit_time = (time.time() - start_time) * 1000000
        
        print(f"  Early exit search: {early_exit_time:.2f}µs")
        
        # Test worst case (target not found)
        worst_target = 9999  # Target that doesn't exist
        start_time = time.time()
        result = linear_search(numbers, worst_target)
        worst_case_time = (time.time() - start_time) * 1000000
        
        print(f"  Worst case (not found): {worst_case_time:.2f}µs")

def demonstrate_search_applications():
    """Demonstrate real-world applications of linear search"""
    print("\n=== Search Applications ===")
    
    # 1. Student grade search
    print("1. Student Grade Search:")
    students = [
        ("Alice", 85), ("Bob", 92), ("Charlie", 78), ("Diana", 95),
        ("Eve", 88), ("Frank", 76), ("Grace", 91), ("Henry", 83)
    ]
    
    target_name = "Charlie"
    for i, (name, grade) in enumerate(students):
        if name == target_name:
            print(f"   {target_name}'s grade: {grade}")
            break
    else:
        print(f"   {target_name} not found")
    
    # 2. Inventory search
    print("\n2. Inventory Search:")
    inventory = [
        ("Laptop", 25, 999.99), ("Mouse", 50, 29.99), ("Keyboard", 30, 59.99),
        ("Monitor", 15, 299.99), ("Headphones", 40, 79.99)
    ]
    
    target_item = "Mouse"
    for name, quantity, price in inventory:
        if name == target_item:
            print(f"   {target_item}: {quantity} in stock, ${price} each")
            break
    else:
        print(f"   {target_item} not found in inventory")
    
    # 3. Text search
    print("\n3. Text Search:")
    text = "The quick brown fox jumps over the lazy dog"
    words = text.split()
    
    target_word = "fox"
    for i, word in enumerate(words):
        if word.lower() == target_word.lower():
            print(f"   '{target_word}' found at word position {i + 1}")
            break
    else:
        print(f"   '{target_word}' not found in text")

if __name__ == "__main__":
    main()
    print()
    demonstrate_search_variations()
    print()
    demonstrate_search_analysis()
    print()
    demonstrate_search_applications()

# ============================================================================
# EXPECTED OUTPUT:
# === Linear Search Algorithm ===
# This program demonstrates linear search on a list of numbers
#
# List: [23, 45, 12, 67, 89, 34, 56, 78, 90, 123, 45, 67, 89, 12, 34]
# List length: 15
#
# Enter a number to search for (or 'q' to quit): 45
# ✓ Found 45 at position 2 (index 1)
#   Value at position: 45
#   All occurrences at positions: [2, 11]
#
# Enter a number to search for (or 'q' to quit): 999
# ✗ 999 not found in the list
#
# Enter a number to search for (or 'q' to quit): q
#
# === Search Statistics ===
# Unique values in list: 10
# Duplicate values: 5
# Most common value: 45 (appears 2 times)
#
# === Performance Analysis ===
# Search for 23: Found at position 1 in 2.15µs
# Search for 90: Found at position 9 in 3.45µs
# Search for 999: Not found in 4.67µs
# Search for 45: Found at position 2 in 1.23µs
# Search for 12: Found at position 3 in 2.89µs
#
# Linear search demonstration complete!
#
# === Search Variations ===
# Test list: [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
#
# 1. Linear Search with Sentinel:
#    Found 50 at index 4
#
# 2. Linear Search with Early Exit (for sorted list):
#    Sorted list: [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
#    35 not found
#
# 3. Linear Search with Custom Comparison:
#    Word list: ['apple', 'banana', 'cherry', 'date', 'elderberry']
#    Found 'cherry' at index 2
#
# === Search Algorithm Analysis ===
# Testing with 100 elements:
#   Linear search: 5.23µs
#   Early exit search: 3.45µs
#   Worst case (not found): 8.91µs
#
# Testing with 1000 elements:
#   Linear search: 12.34µs
#   Early exit search: 7.89µs
#   Worst case (not found): 23.45µs
#
# Testing with 10000 elements:
#   Linear search: 89.67µs
#   Early exit search: 45.23µs
#   Worst case (not found): 156.78µs
#
# === Search Applications ===
# 1. Student Grade Search:
#    Charlie's grade: 78
#
# 2. Inventory Search:
#    Mouse: 50 in stock, $29.99 each
#
# 3. Text Search:
#    'fox' found at word position 4
# ============================================================================ 