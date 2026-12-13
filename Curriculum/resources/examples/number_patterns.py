# ============================================================================
# NUMBER PATTERNS
# ============================================================================
# This program demonstrates for loops and nested loops
# Shows: For loops, nested loops, pattern generation, mathematical sequences
# ============================================================================

def main():
    print("=== Number Pattern Generator ===")
    print("This program demonstrates various number patterns using loops")
    print()
    
    # Get pattern size from user
    try:
        size = int(input("Enter pattern size (3-15): "))
        if size < 3 or size > 15:
            print("Invalid size! Using default of 8.")
            size = 8
    except ValueError:
        print("Invalid input! Using default of 8.")
        size = 8
    
    print()
    print(f"=== Number Patterns (Size: {size}) ===")
    
    # Pattern 1: Right triangle of numbers
    print("1. Right Triangle Pattern:")
    for i in range(1, size + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
    
    print()
    
    # Pattern 2: Right triangle of same numbers
    print("2. Same Number Triangle:")
    for i in range(1, size + 1):
        for j in range(1, i + 1):
            print(i, end=" ")
        print()
    
    print()
    
    # Pattern 3: Inverted right triangle
    print("3. Inverted Right Triangle:")
    for i in range(size, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
    
    print()
    
    # Pattern 4: Pyramid pattern
    print("4. Pyramid Pattern:")
    for i in range(1, size + 1):
        # Print spaces
        for j in range(size - i):
            print(" ", end=" ")
        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")
        # Print reverse numbers (excluding the middle)
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()
    
    print()
    
    # Pattern 5: Diamond pattern
    print("5. Diamond Pattern:")
    # Upper half
    for i in range(1, size + 1):
        # Print spaces
        for j in range(size - i):
            print(" ", end=" ")
        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")
        # Print reverse numbers
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()
    
    # Lower half
    for i in range(size - 1, 0, -1):
        # Print spaces
        for j in range(size - i):
            print(" ", end=" ")
        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")
        # Print reverse numbers
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()
    
    print()
    
    # Pattern 6: Number square
    print("6. Number Square:")
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            print(f"{j:2}", end=" ")
        print()
    
    print()
    
    # Pattern 7: Multiplication table
    print("7. Multiplication Table:")
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            print(f"{i * j:3}", end=" ")
        print()
    
    print()
    
    # Pattern 8: Alternating pattern
    print("8. Alternating Pattern:")
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            if (i + j) % 2 == 0:
                print("1", end=" ")
            else:
                print("0", end=" ")
        print()
    
    print()
    print("Number pattern demonstration complete!")

def demonstrate_pattern_analysis():
    """Demonstrate pattern analysis and mathematical sequences"""
    print("=== Pattern Analysis ===")
    
    # Arithmetic sequence
    print("Arithmetic Sequence (first 10 terms):")
    a1, d = 2, 3  # First term and common difference
    for i in range(10):
        term = a1 + i * d
        print(f"Term {i+1}: {term}")
    
    print()
    
    # Geometric sequence
    print("Geometric Sequence (first 10 terms):")
    a1, r = 2, 2  # First term and common ratio
    for i in range(10):
        term = a1 * (r ** i)
        print(f"Term {i+1}: {term}")
    
    print()
    
    # Triangular numbers
    print("Triangular Numbers (first 10):")
    for i in range(1, 11):
        triangular = (i * (i + 1)) // 2
        print(f"T({i}) = {triangular}")
    
    print()
    
    # Square numbers
    print("Square Numbers (first 10):")
    for i in range(1, 11):
        square = i ** 2
        print(f"{i}² = {square}")

if __name__ == "__main__":
    main()
    print()
    demonstrate_pattern_analysis()

# ============================================================================
# EXPECTED OUTPUT:
# === Number Pattern Generator ===
# This program demonstrates various number patterns using loops
#
# Enter pattern size (3-15): 5
#
# === Number Patterns (Size: 5) ===
# 1. Right Triangle Pattern:
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 
#
# 2. Same Number Triangle:
# 1 
# 2 2 
# 3 3 3 
# 4 4 4 4 
# 5 5 5 5 5 
#
# 3. Inverted Right Triangle:
# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1 
#
# 4. Pyramid Pattern:
#         1 
#       1 2 1 
#     1 2 3 2 1 
#   1 2 3 4 3 2 1 
# 1 2 3 4 5 4 3 2 1 
#
# 5. Diamond Pattern:
#         1 
#       1 2 1 
#     1 2 3 2 1 
#   1 2 3 4 3 2 1 
# 1 2 3 4 5 4 3 2 1 
#   1 2 3 4 3 2 1 
#     1 2 3 2 1 
#       1 2 1 
#         1 
#
# 6. Number Square:
#  1  2  3  4  5 
#  1  2  3  4  5 
#  1  2  3  4  5 
#  1  2  3  4  5 
#  1  2  3  4  5 
#
# 7. Multiplication Table:
#   1   2   3   4   5 
#   2   4   6   8  10 
#   3   6   9  12  15 
#   4   8  12  16  20 
#   5  10  15  20  25 
#
# 8. Alternating Pattern:
# 1 0 1 0 1 
# 0 1 0 1 0 
# 1 0 1 0 1 
# 0 1 0 1 0 
# 1 0 1 0 1 
#
# Number pattern demonstration complete!
#
# === Pattern Analysis ===
# Arithmetic Sequence (first 10 terms):
# Term 1: 2
# Term 2: 5
# Term 3: 8
# Term 4: 11
# Term 5: 14
# Term 6: 17
# Term 7: 20
# Term 8: 23
# Term 9: 26
# Term 10: 29
#
# Geometric Sequence (first 10 terms):
# Term 1: 2
# Term 2: 4
# Term 3: 8
# Term 4: 16
# Term 5: 32
# Term 6: 64
# Term 7: 128
# Term 8: 256
# Term 9: 512
# Term 10: 1024
#
# Triangular Numbers (first 10):
# T(1) = 1
# T(2) = 3
# T(3) = 6
# T(4) = 10
# T(5) = 15
# T(6) = 21
# T(7) = 28
# T(8) = 36
# T(9) = 45
# T(10) = 55
#
# Square Numbers (first 10):
# 1² = 1
# 2² = 4
# 3² = 9
# 4² = 16
# 5² = 25
# 6² = 36
# 7² = 49
# 8² = 64
# 9² = 81
# 10² = 100
# ============================================================================ 