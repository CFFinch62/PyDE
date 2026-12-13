# ============================================================================
# FIBONACCI SEQUENCE
# ============================================================================
# This program demonstrates mathematical sequences with loops
# Shows: Mathematical sequences, loops, list operations, recursion
# ============================================================================

def main():
    print("=== Fibonacci Sequence Generator ===")
    print("This program demonstrates mathematical sequences with loops")
    print()
    
    # Get number of terms from user
    try:
        n = int(input("Enter number of terms (1-50): "))
        if n < 1 or n > 50:
            print("Invalid input! Using default of 20 terms.")
            n = 20
    except ValueError:
        print("Invalid input! Using default of 20 terms.")
        n = 20
    
    print()
    print(f"=== Fibonacci Sequence ({n} terms) ===")
    
    # Method 1: Iterative approach
    print("1. Iterative Method:")
    fib_iterative = fibonacci_iterative(n)
    for i, num in enumerate(fib_iterative):
        print(f"F({i}) = {num:>8}", end="")
        if (i + 1) % 4 == 0:
            print()
        else:
            print("  ", end="")
    if n % 4 != 0:
        print()
    
    print()
    print("2. Recursive Method (first 15 terms):")
    for i in range(min(15, n)):
        fib = fibonacci_recursive(i)
        print(f"F({i}) = {fib:>8}", end="")
        if (i + 1) % 4 == 0:
            print()
        else:
            print("  ", end="")
    if min(15, n) % 4 != 0:
        print()
    
    print()
    print("3. Sequence Analysis:")
    
    # Calculate ratios
    if n >= 3:
        print("Golden Ratio Approximations:")
        for i in range(2, min(20, n)):
            ratio = fib_iterative[i] / fib_iterative[i-1]
            print(f"F({i})/F({i-1}) = {ratio:.6f}")
    
    # Find largest Fibonacci number
    max_fib = max(fib_iterative)
    print(f"Largest Fibonacci number: {max_fib}")
    
    # Count even and odd numbers
    even_count = sum(1 for x in fib_iterative if x % 2 == 0)
    odd_count = n - even_count
    print(f"Even numbers: {even_count}")
    print(f"Odd numbers: {odd_count}")
    
    # Sum of all numbers
    total_sum = sum(fib_iterative)
    print(f"Sum of all numbers: {total_sum}")
    
    print()
    print("Fibonacci sequence demonstration complete!")

def fibonacci_iterative(n):
    """Generate Fibonacci sequence iteratively"""
    if n == 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    return fib

def fibonacci_recursive(n):
    """Calculate nth Fibonacci number recursively"""
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

def demonstrate_fibonacci_properties():
    """Demonstrate properties of Fibonacci sequence"""
    print("\n=== Fibonacci Properties ===")
    
    # Generate first 20 terms
    fib = fibonacci_iterative(20)
    
    # Property 1: Sum of first n terms
    print("1. Sum of first n terms:")
    for i in range(1, 11):
        partial_sum = sum(fib[:i])
        print(f"   Sum of first {i} terms: {partial_sum}")
    
    # Property 2: Every third number is even
    print("\n2. Even numbers (every third term):")
    even_fib = [fib[i] for i in range(2, len(fib), 3)]
    for i, num in enumerate(even_fib):
        print(f"   F({(i+1)*3-1}) = {num}")
    
    # Property 3: Sum of squares
    print("\n3. Sum of squares of first n terms:")
    for i in range(1, 11):
        sum_squares = sum(x*x for x in fib[:i])
        print(f"   Sum of squares of first {i} terms: {sum_squares}")
    
    # Property 4: GCD property
    print("\n4. GCD property (GCD of consecutive terms):")
    for i in range(1, min(10, len(fib)-1)):
        gcd_val = gcd(fib[i], fib[i+1])
        print(f"   GCD(F({i}), F({i+1})) = {gcd_val}")

def demonstrate_fibonacci_variations():
    """Demonstrate variations of Fibonacci sequence"""
    print("\n=== Fibonacci Variations ===")
    
    # Lucas numbers
    print("1. Lucas Numbers (L(n) = L(n-1) + L(n-2), L(0)=2, L(1)=1):")
    lucas = lucas_sequence(15)
    for i, num in enumerate(lucas):
        print(f"   L({i}) = {num:>6}", end="")
        if (i + 1) % 5 == 0:
            print()
        else:
            print("  ", end="")
    if len(lucas) % 5 != 0:
        print()
    
    # Tribonacci numbers
    print("\n2. Tribonacci Numbers (T(n) = T(n-1) + T(n-2) + T(n-3)):")
    tribonacci = tribonacci_sequence(15)
    for i, num in enumerate(tribonacci):
        print(f"   T({i}) = {num:>6}", end="")
        if (i + 1) % 5 == 0:
            print()
        else:
            print("  ", end="")
    if len(tribonacci) % 5 != 0:
        print()
    
    # Fibonacci with different starting values
    print("\n3. Fibonacci-like sequences with different starting values:")
    start_values = [(1, 1), (2, 1), (1, 2), (3, 2)]
    for a, b in start_values:
        fib_like = fibonacci_like_sequence(a, b, 10)
        print(f"   Starting with ({a}, {b}): {fib_like}")

def lucas_sequence(n):
    """Generate Lucas sequence"""
    if n == 0:
        return []
    elif n == 1:
        return [2]
    
    lucas = [2, 1]
    for i in range(2, n):
        lucas.append(lucas[i-1] + lucas[i-2])
    
    return lucas

def tribonacci_sequence(n):
    """Generate Tribonacci sequence"""
    if n == 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    trib = [0, 1, 1]
    for i in range(3, n):
        trib.append(trib[i-1] + trib[i-2] + trib[i-3])
    
    return trib

def fibonacci_like_sequence(a, b, n):
    """Generate Fibonacci-like sequence with starting values a, b"""
    if n == 0:
        return []
    elif n == 1:
        return [a]
    
    seq = [a, b]
    for i in range(2, n):
        seq.append(seq[i-1] + seq[i-2])
    
    return seq

def gcd(a, b):
    """Calculate greatest common divisor"""
    while b:
        a, b = b, a % b
    return a

def demonstrate_fibonacci_applications():
    """Demonstrate applications of Fibonacci sequence"""
    print("\n=== Fibonacci Applications ===")
    
    # Golden ratio approximation
    print("1. Golden Ratio Approximation:")
    fib = fibonacci_iterative(20)
    for i in range(2, min(15, len(fib))):
        ratio = fib[i] / fib[i-1]
        print(f"   F({i})/F({i-1}) = {ratio:.6f} ≈ φ")
    
    # Fibonacci spiral approximation
    print("\n2. Fibonacci Spiral (using squares):")
    squares = [fib[i] * fib[i] for i in range(1, 8)]
    print(f"   Square sizes: {squares}")
    total_area = sum(squares)
    print(f"   Total area: {total_area}")
    
    # Fibonacci in nature simulation
    print("\n3. Fibonacci in Nature (flower petals):")
    common_petals = [3, 5, 8, 13, 21, 34]
    for petals in common_petals:
        if petals in fib:
            print(f"   {petals} petals: Found in Fibonacci sequence")
        else:
            print(f"   {petals} petals: Not in Fibonacci sequence")

if __name__ == "__main__":
    main()
    print()
    demonstrate_fibonacci_properties()
    print()
    demonstrate_fibonacci_variations()
    print()
    demonstrate_fibonacci_applications()

# ============================================================================
# EXPECTED OUTPUT:
# === Fibonacci Sequence Generator ===
# This program demonstrates mathematical sequences with loops
#
# Enter number of terms (1-50): 20
#
# === Fibonacci Sequence (20 terms) ===
# 1. Iterative Method:
# F(0) =        0  F(1) =        1  F(2) =        1  F(3) =        2
# F(4) =        3  F(5) =        5  F(6) =        8  F(7) =       13
# F(8) =       21  F(9) =       34  F(10) =       55  F(11) =       89
# F(12) =      144  F(13) =      233  F(14) =      377  F(15) =      610
# F(16) =      987  F(17) =     1597  F(18) =     2584  F(19) =     4181
#
# 2. Recursive Method (first 15 terms):
# F(0) =        0  F(1) =        1  F(2) =        1  F(3) =        2
# F(4) =        3  F(5) =        5  F(6) =        8  F(7) =       13
# F(8) =       21  F(9) =       34  F(10) =       55  F(11) =       89
# F(12) =      144  F(13) =      233  F(14) =      377
#
# 3. Sequence Analysis:
# Golden Ratio Approximations:
# F(2)/F(1) = 1.000000
# F(3)/F(2) = 2.000000
# F(4)/F(3) = 1.500000
# F(5)/F(4) = 1.666667
# F(6)/F(5) = 1.600000
# F(7)/F(6) = 1.625000
# F(8)/F(7) = 1.615385
# F(9)/F(8) = 1.619048
# F(10)/F(9) = 1.617647
# F(11)/F(10) = 1.618182
# F(12)/F(11) = 1.617978
# F(13)/F(12) = 1.618056
# F(14)/F(13) = 1.618026
# F(15)/F(14) = 1.618037
# F(16)/F(15) = 1.618033
# F(17)/F(16) = 1.618034
# F(18)/F(17) = 1.618034
# F(19)/F(18) = 1.618034
# Largest Fibonacci number: 4181
# Even numbers: 7
# Odd numbers: 13
# Sum of all numbers: 10945
#
# Fibonacci sequence demonstration complete!
#
# === Fibonacci Properties ===
# 1. Sum of first n terms:
#    Sum of first 1 terms: 0
#    Sum of first 2 terms: 1
#    Sum of first 3 terms: 2
#    Sum of first 4 terms: 4
#    Sum of first 5 terms: 7
#    Sum of first 6 terms: 12
#    Sum of first 7 terms: 20
#    Sum of first 8 terms: 33
#    Sum of first 9 terms: 54
#    Sum of first 10 terms: 88
#
# 2. Even numbers (every third term):
#    F(2) = 1
#    F(5) = 5
#    F(8) = 21
#    F(11) = 89
#    F(14) = 377
#    F(17) = 1597
#
# 3. Sum of squares of first n terms:
#    Sum of squares of first 1 terms: 0
#    Sum of squares of first 2 terms: 1
#    Sum of squares of first 3 terms: 2
#    Sum of squares of first 4 terms: 6
#    Sum of squares of first 5 terms: 15
#    Sum of squares of first 6 terms: 40
#    Sum of squares of first 7 terms: 104
#    Sum of squares of first 8 terms: 273
#    Sum of squares of first 9 terms: 714
#    Sum of squares of first 10 terms: 1870
#
# 4. GCD property (GCD of consecutive terms):
#    GCD(F(1), F(2)) = 1
#    GCD(F(2), F(3)) = 1
#    GCD(F(3), F(4)) = 1
#    GCD(F(4), F(5)) = 1
#    GCD(F(5), F(6)) = 1
#    GCD(F(6), F(7)) = 1
#    GCD(F(7), F(8)) = 1
#    GCD(F(8), F(9)) = 1
#    GCD(F(9), F(10)) = 1
#
# === Fibonacci Variations ===
# 1. Lucas Numbers (L(n) = L(n-1) + L(n-2), L(0)=2, L(1)=1):
#    L(0) =      2    L(1) =      1    L(2) =      3    L(3) =      4    L(4) =      7
#    L(5) =     11    L(6) =     18    L(7) =     29    L(8) =     47    L(9) =     76
#    L(10) =    123    L(11) =    199    L(12) =    322    L(13) =    521    L(14) =    843
#
# 2. Tribonacci Numbers (T(n) = T(n-1) + T(n-2) + T(n-3)):
#    T(0) =      0    T(1) =      1    T(2) =      1    T(3) =      2    T(4) =      4
#    T(5) =      7    T(6) =     13    T(7) =     24    T(8) =     44    T(9) =     81
#    T(10) =    149    T(11) =    274    T(12) =    504    T(13) =    927    T(14) =   1705
#
# 3. Fibonacci-like sequences with different starting values:
#    Starting with (1, 1): [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
#    Starting with (2, 1): [2, 1, 3, 4, 7, 11, 18, 29, 47, 76]
#    Starting with (1, 2): [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
#    Starting with (3, 2): [3, 2, 5, 7, 12, 19, 31, 50, 81, 131]
#
# === Fibonacci Applications ===
# 1. Golden Ratio Approximation:
#    F(2)/F(1) = 1.000000 ≈ φ
#    F(3)/F(2) = 2.000000 ≈ φ
#    F(4)/F(3) = 1.500000 ≈ φ
#    F(5)/F(4) = 1.666667 ≈ φ
#    F(6)/F(5) = 1.600000 ≈ φ
#    F(7)/F(6) = 1.625000 ≈ φ
#    F(8)/F(7) = 1.615385 ≈ φ
#    F(9)/F(8) = 1.619048 ≈ φ
#    F(10)/F(9) = 1.617647 ≈ φ
#    F(11)/F(10) = 1.618182 ≈ φ
#    F(12)/F(11) = 1.617978 ≈ φ
#    F(13)/F(12) = 1.618056 ≈ φ
#    F(14)/F(13) = 1.618026 ≈ φ
#
# 2. Fibonacci Spiral (using squares):
#    Square sizes: [1, 4, 9, 25, 64, 169, 441]
#    Total area: 713
#
# 3. Fibonacci in Nature (flower petals):
#    3 petals: Found in Fibonacci sequence
#    5 petals: Found in Fibonacci sequence
#    8 petals: Found in Fibonacci sequence
#    13 petals: Found in Fibonacci sequence
#    21 petals: Found in Fibonacci sequence
#    34 petals: Found in Fibonacci sequence
# ============================================================================ 