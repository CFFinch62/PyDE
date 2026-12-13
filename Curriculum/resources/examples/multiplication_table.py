# ============================================================================
# MULTIPLICATION TABLE
# ============================================================================
# This program demonstrates nested loop patterns
# Shows: Nested loops, table generation, formatting, mathematical patterns
# ============================================================================

def main():
    print("=== Multiplication Table Generator ===")
    print("This program demonstrates nested loop patterns")
    print()
    
    # Get table size from user
    try:
        size = int(input("Enter table size (1-20): "))
        if size < 1 or size > 20:
            print("Invalid size! Using default of 10.")
            size = 10
    except ValueError:
        print("Invalid input! Using default of 10.")
        size = 10
    
    print()
    print(f"=== Multiplication Table ({size}x{size}) ===")
    
    # Generate multiplication table
    generate_multiplication_table(size)
    
    print()
    print("=== Additional Table Patterns ===")
    
    # Generate different table patterns
    generate_addition_table(size)
    generate_power_table(size)
    generate_pattern_table(size)
    
    print()
    print("Multiplication table demonstration complete!")

def generate_multiplication_table(size):
    """Generate a standard multiplication table"""
    print("1. Standard Multiplication Table:")
    
    # Print header row
    print("   ", end="")
    for j in range(1, size + 1):
        print(f"{j:4}", end="")
    print()
    
    # Print separator line
    print("   " + "-" * (size * 4))
    
    # Print table rows
    for i in range(1, size + 1):
        print(f"{i:2} |", end="")
        for j in range(1, size + 1):
            print(f"{i * j:4}", end="")
        print()

def generate_addition_table(size):
    """Generate an addition table"""
    print("\n2. Addition Table:")
    
    # Print header row
    print("   ", end="")
    for j in range(1, size + 1):
        print(f"{j:4}", end="")
    print()
    
    # Print separator line
    print("   " + "-" * (size * 4))
    
    # Print table rows
    for i in range(1, size + 1):
        print(f"{i:2} |", end="")
        for j in range(1, size + 1):
            print(f"{i + j:4}", end="")
        print()

def generate_power_table(size):
    """Generate a power table (i^j)"""
    print("\n3. Power Table (i^j):")
    
    # Print header row
    print("   ", end="")
    for j in range(1, size + 1):
        print(f"{j:8}", end="")
    print()
    
    # Print separator line
    print("   " + "-" * (size * 8))
    
    # Print table rows
    for i in range(1, size + 1):
        print(f"{i:2} |", end="")
        for j in range(1, size + 1):
            result = i ** j
            print(f"{result:8}", end="")
        print()

def generate_pattern_table(size):
    """Generate a pattern table with different mathematical operations"""
    print("\n4. Pattern Table (i*j + i + j):")
    
    # Print header row
    print("   ", end="")
    for j in range(1, size + 1):
        print(f"{j:4}", end="")
    print()
    
    # Print separator line
    print("   " + "-" * (size * 4))
    
    # Print table rows
    for i in range(1, size + 1):
        print(f"{i:2} |", end="")
        for j in range(1, size + 1):
            result = i * j + i + j
            print(f"{result:4}", end="")
        print()

def demonstrate_table_analysis():
    """Demonstrate analysis of table patterns"""
    print("\n=== Table Pattern Analysis ===")
    
    size = 5
    print(f"Analyzing {size}x{size} multiplication table:")
    
    # Calculate row sums
    print("\nRow sums:")
    for i in range(1, size + 1):
        row_sum = sum(i * j for j in range(1, size + 1))
        print(f"Row {i}: {row_sum}")
    
    # Calculate column sums
    print("\nColumn sums:")
    for j in range(1, size + 1):
        col_sum = sum(i * j for i in range(1, size + 1))
        print(f"Column {j}: {col_sum}")
    
    # Find maximum and minimum values
    max_val = max(i * j for i in range(1, size + 1) for j in range(1, size + 1))
    min_val = min(i * j for i in range(1, size + 1) for j in range(1, size + 1))
    print(f"\nMaximum value: {max_val}")
    print(f"Minimum value: {min_val}")
    
    # Count even and odd numbers
    even_count = sum(1 for i in range(1, size + 1) for j in range(1, size + 1) if (i * j) % 2 == 0)
    odd_count = size * size - even_count
    print(f"Even numbers: {even_count}")
    print(f"Odd numbers: {odd_count}")

def demonstrate_custom_tables():
    """Demonstrate custom table generation"""
    print("\n=== Custom Table Generation ===")
    
    # Fibonacci-like table
    print("5. Fibonacci-like Table (F(i,j) = F(i-1,j) + F(i,j-1)):")
    size = 6
    
    # Initialize table with first row and column as 1
    table = [[1 for _ in range(size)] for _ in range(size)]
    
    # Fill the table using the recurrence relation
    for i in range(1, size):
        for j in range(1, size):
            table[i][j] = table[i-1][j] + table[i][j-1]
    
    # Print the table
    print("   ", end="")
    for j in range(size):
        print(f"{j+1:4}", end="")
    print()
    print("   " + "-" * (size * 4))
    
    for i in range(size):
        print(f"{i+1:2} |", end="")
        for j in range(size):
            print(f"{table[i][j]:4}", end="")
        print()
    
    # Triangular number table
    print("\n6. Triangular Number Table:")
    for i in range(1, 6):
        print(f"Row {i}:", end=" ")
        for j in range(1, i + 1):
            triangular = (j * (j + 1)) // 2
            print(f"{triangular:3}", end=" ")
        print()

def demonstrate_table_properties():
    """Demonstrate mathematical properties of tables"""
    print("\n=== Table Properties ===")
    
    size = 4
    print(f"Properties of {size}x{size} multiplication table:")
    
    # Symmetry property
    print("\n1. Symmetry Property:")
    print("   The table is symmetric: a[i][j] = a[j][i]")
    for i in range(1, size + 1):
        for j in range(i, size + 1):
            print(f"   {i}×{j} = {j}×{i} = {i * j}")
    
    # Diagonal property
    print("\n2. Diagonal Property:")
    print("   Diagonal elements are perfect squares:")
    for i in range(1, size + 1):
        print(f"   {i}×{i} = {i * i} = {i}²")
    
    # Row and column patterns
    print("\n3. Row Patterns:")
    for i in range(1, size + 1):
        row = [i * j for j in range(1, size + 1)]
        print(f"   Row {i}: {row} (common factor: {i})")
    
    print("\n4. Column Patterns:")
    for j in range(1, size + 1):
        col = [i * j for i in range(1, size + 1)]
        print(f"   Column {j}: {col} (common factor: {j})")

if __name__ == "__main__":
    main()
    print()
    demonstrate_table_analysis()
    print()
    demonstrate_custom_tables()
    print()
    demonstrate_table_properties()

# ============================================================================
# EXPECTED OUTPUT:
# === Multiplication Table Generator ===
# This program demonstrates nested loop patterns
#
# Enter table size (1-20): 5
#
# === Multiplication Table (5x5) ===
# 1. Standard Multiplication Table:
#      1   2   3   4   5
#    --------------------
#  1 |   1   2   3   4   5
#  2 |   2   4   6   8  10
#  3 |   3   6   9  12  15
#  4 |   4   8  12  16  20
#  5 |   5  10  15  20  25
#
# === Additional Table Patterns ===
# 2. Addition Table:
#      1   2   3   4   5
#    --------------------
#  1 |   2   3   4   5   6
#  2 |   3   4   5   6   7
#  3 |   4   5   6   7   8
#  4 |   5   6   7   8   9
#  5 |   6   7   8   9  10
#
# 3. Power Table (i^j):
#      1       2       3       4       5
#    ----------------------------------------
#  1 |       1       1       1       1       1
#  2 |       2       4       8      16      32
#  3 |       3       9      27      81     243
#  4 |       4      16      64     256    1024
#  5 |       5      25     125     625    3125
#
# 4. Pattern Table (i*j + i + j):
#      1   2   3   4   5
#    --------------------
#  1 |   3   4   5   6   7
#  2 |   4   6   8  10  12
#  3 |   5   8  11  14  17
#  4 |   6  10  14  18  22
#  5 |   7  12  17  22  27
#
# Multiplication table demonstration complete!
#
# === Table Pattern Analysis ===
# Analyzing 5x5 multiplication table:
#
# Row sums:
# Row 1: 15
# Row 2: 30
# Row 3: 45
# Row 4: 60
# Row 5: 75
#
# Column sums:
# Column 1: 15
# Column 2: 30
# Column 3: 45
# Column 4: 60
# Column 5: 75
#
# Maximum value: 25
# Minimum value: 1
# Even numbers: 12
# Odd numbers: 13
#
# === Custom Table Generation ===
# 5. Fibonacci-like Table (F(i,j) = F(i-1,j) + F(i,j-1)):
#      1   2   3   4   5   6
#    -------------------------
#  1 |   1   1   1   1   1   1
#  2 |   1   2   3   4   5   6
#  3 |   1   3   6  10  15  21
#  4 |   1   4  10  20  35  56
#  5 |   1   5  15  35  70 126
#  6 |   1   6  21  56 126 252
#
# 6. Triangular Number Table:
# Row 1:   1 
# Row 2:   1   3 
# Row 3:   1   3   6 
# Row 4:   1   3   6  10 
# Row 5:   1   3   6  10  15 
#
# === Table Properties ===
# Properties of 4x4 multiplication table:
#
# 1. Symmetry Property:
#    The table is symmetric: a[i][j] = a[j][i]
#    1×1 = 1×1 = 1
#    1×2 = 2×1 = 2
#    1×3 = 3×1 = 3
#    1×4 = 4×1 = 4
#    2×2 = 2×2 = 4
#    2×3 = 3×2 = 6
#    2×4 = 4×2 = 8
#    3×3 = 3×3 = 9
#    3×4 = 4×3 = 12
#    4×4 = 4×4 = 16
#
# 2. Diagonal Property:
#    Diagonal elements are perfect squares:
#    1×1 = 1 = 1²
#    2×2 = 4 = 2²
#    3×3 = 9 = 3²
#    4×4 = 16 = 4²
#
# 3. Row Patterns:
#    Row 1: [1, 2, 3, 4] (common factor: 1)
#    Row 2: [2, 4, 6, 8] (common factor: 2)
#    Row 3: [3, 6, 9, 12] (common factor: 3)
#    Row 4: [4, 8, 12, 16] (common factor: 4)
#
# 4. Column Patterns:
#    Column 1: [1, 2, 3, 4] (common factor: 1)
#    Column 2: [2, 4, 6, 8] (common factor: 2)
#    Column 3: [3, 6, 9, 12] (common factor: 3)
#    Column 4: [4, 8, 12, 16] (common factor: 4)
# ============================================================================ 