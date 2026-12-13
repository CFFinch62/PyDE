# ============================================================================
# FUNCTION LIBRARY
# ============================================================================
# This program demonstrates function definitions and usage
# Shows: Function definitions, parameters, return values, scope
# ============================================================================

def main():
    print("=== Function Library Demo ===")
    print("This program demonstrates various function concepts")
    print()
    
    # Demonstrate basic functions
    print("=== Basic Functions ===")
    
    # Function with no parameters
    print("1. Function with no parameters:")
    greet()
    
    # Function with parameters
    print("\n2. Function with parameters:")
    greet_person("Alice")
    greet_person("Bob", "Good evening")
    
    # Function with return value
    print("\n3. Function with return value:")
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")
    
    # Function with multiple return values
    print("\n4. Function with multiple return values:")
    quotient, remainder = divide_numbers(17, 5)
    print(f"17 ÷ 5 = {quotient} remainder {remainder}")
    
    # Function with default parameters
    print("\n5. Function with default parameters:")
    print_power(2, 3)
    print_power(2)  # Uses default exponent of 2
    print_power()   # Uses default base of 2 and exponent of 2
    
    # Function with variable arguments
    print("\n6. Function with variable arguments:")
    sum_all = calculate_sum(1, 2, 3, 4, 5)
    print(f"Sum of 1, 2, 3, 4, 5 = {sum_all}")
    
    # Demonstrate mathematical functions
    print("\n=== Mathematical Functions ===")
    
    numbers = [4, 9, 16, 25, 36]
    print(f"Numbers: {numbers}")
    
    # Apply different mathematical operations
    print(f"Square roots: {[square_root(n) for n in numbers]}")
    print(f"Squares: {[square(n) for n in numbers]}")
    print(f"Factorials: {[factorial(n) for n in [1, 2, 3, 4, 5]]}")
    print(f"Prime check: {[is_prime(n) for n in [2, 3, 4, 5, 6, 7, 8, 9, 10]]}")
    
    # Demonstrate string functions
    print("\n=== String Functions ===")
    
    text = "Hello World Python Programming"
    print(f"Original text: '{text}'")
    print(f"Word count: {count_words(text)}")
    print(f"Character count: {count_characters(text)}")
    print(f"Reversed: '{reverse_string(text)}'")
    print(f"Uppercase: '{to_uppercase(text)}'")
    print(f"Lowercase: '{to_lowercase(text)}'")
    print(f"Title case: '{to_title_case(text)}'")
    
    # Demonstrate list functions
    print("\n=== List Functions ===")
    
    sample_list = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    print(f"Original list: {sample_list}")
    print(f"Unique elements: {remove_duplicates(sample_list)}")
    print(f"Sorted list: {sort_list(sample_list)}")
    print(f"Reversed list: {reverse_list(sample_list)}")
    print(f"Sum: {sum_list(sample_list)}")
    print(f"Average: {average_list(sample_list):.2f}")
    print(f"Maximum: {find_max(sample_list)}")
    print(f"Minimum: {find_min(sample_list)}")
    
    # Demonstrate utility functions
    print("\n=== Utility Functions ===")
    
    # Temperature conversion
    celsius = 25
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius}°C = {fahrenheit}°F")
    
    # Currency conversion
    usd = 100
    eur = usd_to_eur(usd)
    print(f"${usd} = €{eur:.2f}")
    
    # Time conversion
    seconds = 3661
    hours, minutes, secs = seconds_to_time(seconds)
    print(f"{seconds} seconds = {hours}h {minutes}m {secs}s")
    
    # Demonstrate advanced function concepts
    print("\n=== Advanced Function Concepts ===")
    
    # Nested functions
    print("1. Nested functions:")
    outer_result = outer_function(10)
    print(f"Result from nested function: {outer_result}")
    
    # Functions as parameters
    print("\n2. Functions as parameters:")
    numbers = [1, 2, 3, 4, 5]
    print(f"Original: {numbers}")
    print(f"Doubled: {apply_function(numbers, double)}")
    print(f"Squared: {apply_function(numbers, square)}")
    print(f"Cubed: {apply_function(numbers, cube)}")
    
    # Lambda functions
    print("\n3. Lambda functions:")
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even_numbers = filter_list(numbers, lambda x: x % 2 == 0)
    odd_numbers = filter_list(numbers, lambda x: x % 2 == 1)
    print(f"Even numbers: {even_numbers}")
    print(f"Odd numbers: {odd_numbers}")
    
    # Recursive functions
    print("\n4. Recursive functions:")
    n = 5
    print(f"Fibonacci({n}) = {fibonacci(n)}")
    print(f"Factorial({n}) = {factorial_recursive(n)}")
    print(f"Sum of digits in 12345 = {sum_digits(12345)}")
    
    print()
    print("Function library demonstration complete!")

# Basic Functions
def greet():
    """Function with no parameters"""
    print("Hello! Welcome to the function library.")

def greet_person(name, greeting="Hello"):
    """Function with parameters and default value"""
    print(f"{greeting}, {name}!")

def add_numbers(a, b):
    """Function with return value"""
    return a + b

def divide_numbers(dividend, divisor):
    """Function with multiple return values"""
    quotient = dividend // divisor
    remainder = dividend % divisor
    return quotient, remainder

def print_power(base=2, exponent=2):
    """Function with default parameters"""
    result = base ** exponent
    print(f"{base}^{exponent} = {result}")

def calculate_sum(*args):
    """Function with variable arguments"""
    return sum(args)

# Mathematical Functions
def square_root(n):
    """Calculate square root"""
    return n ** 0.5

def square(n):
    """Calculate square"""
    return n ** 2

def cube(n):
    """Calculate cube"""
    return n ** 3

def double(n):
    """Double a number"""
    return n * 2

def factorial(n):
    """Calculate factorial iteratively"""
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    """Calculate factorial recursively"""
    if n < 0:
        return None
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# String Functions
def count_words(text):
    """Count words in a string"""
    return len(text.split())

def count_characters(text):
    """Count characters in a string (excluding spaces)"""
    return len(text.replace(" ", ""))

def reverse_string(text):
    """Reverse a string"""
    return text[::-1]

def to_uppercase(text):
    """Convert string to uppercase"""
    return text.upper()

def to_lowercase(text):
    """Convert string to lowercase"""
    return text.lower()

def to_title_case(text):
    """Convert string to title case"""
    return text.title()

# List Functions
def remove_duplicates(lst):
    """Remove duplicates from a list"""
    return list(set(lst))

def sort_list(lst):
    """Sort a list"""
    return sorted(lst)

def reverse_list(lst):
    """Reverse a list"""
    return lst[::-1]

def sum_list(lst):
    """Sum all elements in a list"""
    return sum(lst)

def average_list(lst):
    """Calculate average of list elements"""
    return sum(lst) / len(lst) if lst else 0

def find_max(lst):
    """Find maximum value in a list"""
    return max(lst) if lst else None

def find_min(lst):
    """Find minimum value in a list"""
    return min(lst) if lst else None

def apply_function(lst, func):
    """Apply a function to each element in a list"""
    return [func(x) for x in lst]

def filter_list(lst, condition):
    """Filter list based on a condition"""
    return [x for x in lst if condition(x)]

# Utility Functions
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def usd_to_eur(usd):
    """Convert USD to EUR (approximate rate)"""
    return usd * 0.85

def seconds_to_time(seconds):
    """Convert seconds to hours, minutes, seconds"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return hours, minutes, secs

# Advanced Functions
def outer_function(x):
    """Demonstrate nested functions"""
    def inner_function(y):
        return y * 2
    
    def another_inner_function(z):
        return z + 10
    
    result1 = inner_function(x)
    result2 = another_inner_function(result1)
    return result2

def fibonacci(n):
    """Calculate Fibonacci number recursively"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def sum_digits(n):
    """Sum the digits of a number recursively"""
    if n < 10:
        return n
    else:
        return n % 10 + sum_digits(n // 10)

def demonstrate_function_scope():
    """Demonstrate function scope and variable visibility"""
    print("\n=== Function Scope Demo ===")
    
    # Global variable
    global_var = "I'm global"
    
    def inner_scope_function():
        # Local variable
        local_var = "I'm local"
        print(f"Inside function: {local_var}")
        print(f"Inside function can see: {global_var}")
    
    print(f"Outside function: {global_var}")
    inner_scope_function()
    # print(local_var)  # This would cause an error

def demonstrate_decorators():
    """Demonstrate function decorators"""
    print("\n=== Decorator Demo ===")
    
    def timer_decorator(func):
        """Decorator to measure function execution time"""
        import time
        
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
            return result
        
        return wrapper
    
    @timer_decorator
    def slow_function():
        """A function that takes some time to execute"""
        import time
        time.sleep(0.1)
        return "Done!"
    
    result = slow_function()
    print(f"Result: {result}")

def demonstrate_generators():
    """Demonstrate generator functions"""
    print("\n=== Generator Demo ===")
    
    def number_generator(start, end, step=1):
        """Generate numbers from start to end with given step"""
        current = start
        while current <= end:
            yield current
            current += step
    
    def fibonacci_generator(n):
        """Generate first n Fibonacci numbers"""
        a, b = 0, 1
        count = 0
        while count < n:
            yield a
            a, b = b, a + b
            count += 1
    
    print("Number generator:")
    for num in number_generator(1, 10, 2):
        print(num, end=" ")
    print()
    
    print("Fibonacci generator:")
    for fib in fibonacci_generator(10):
        print(fib, end=" ")
    print()

if __name__ == "__main__":
    main()
    print()
    demonstrate_function_scope()
    print()
    demonstrate_decorators()
    print()
    demonstrate_generators()

# ============================================================================
# EXPECTED OUTPUT:
# === Function Library Demo ===
# This program demonstrates various function concepts
#
# === Basic Functions ===
# 1. Function with no parameters:
# Hello! Welcome to the function library.
#
# 2. Function with parameters:
# Hello, Alice!
# Good evening, Bob!
#
# 3. Function with return value:
# 5 + 3 = 8
#
# 4. Function with multiple return values:
# 17 ÷ 5 = 3 remainder 2
#
# 5. Function with default parameters:
# 2^3 = 8
# 2^2 = 4
# 2^2 = 4
#
# 6. Function with variable arguments:
# Sum of 1, 2, 3, 4, 5 = 15
#
# === Mathematical Functions ===
# Numbers: [4, 9, 16, 25, 36]
# Square roots: [2.0, 3.0, 4.0, 5.0, 6.0]
# Squares: [16, 81, 256, 625, 1296]
# Factorials: [1, 2, 6, 24, 120]
# Prime check: [True, True, False, True, False, True, False, False, False]
#
# === String Functions ===
# Original text: 'Hello World Python Programming'
# Word count: 4
# Character count: 25
# Reversed: 'gnimmargorP nohtyP dlroW olleH'
# Uppercase: 'HELLO WORLD PYTHON PROGRAMMING'
# Lowercase: 'hello world python programming'
# Title case: 'Hello World Python Programming'
#
# === List Functions ===
# Original list: [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
# Unique elements: [1, 2, 3, 4, 5, 6, 9]
# Sorted list: [1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9]
# Reversed list: [5, 3, 5, 6, 2, 9, 5, 1, 4, 1, 3]
# Sum: 44
# Average: 4.00
# Maximum: 9
# Minimum: 1
#
# === Utility Functions ===
# 25°C = 77.0°F
# $100 = €85.00
# 3661 seconds = 1h 1m 1s
#
# === Advanced Function Concepts ===
# 1. Nested functions:
# Result from nested function: 30
#
# 2. Functions as parameters:
# Original: [1, 2, 3, 4, 5]
# Doubled: [2, 4, 6, 8, 10]
# Squared: [1, 4, 9, 16, 25]
# Cubed: [1, 8, 27, 64, 125]
#
# 3. Lambda functions:
# Even numbers: [2, 4, 6, 8, 10]
# Odd numbers: [1, 3, 5, 7, 9]
#
# 4. Recursive functions:
# Fibonacci(5) = 5
# Factorial(5) = 120
# Sum of digits in 12345 = 15
#
# Function library demonstration complete!
#
# === Function Scope Demo ===
# Outside function: I'm global
# Inside function: I'm local
# Inside function can see: I'm global
#
# === Decorator Demo ===
# slow_function took 0.1001 seconds
# Result: Done!
#
# === Generator Demo ===
# Number generator:
# 1 3 5 7 9 
# Fibonacci generator:
# 0 1 1 2 3 5 8 13 21 34 
# ============================================================================ 