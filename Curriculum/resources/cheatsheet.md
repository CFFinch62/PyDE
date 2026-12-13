# Python Syntax Reference - PyDE Curriculum

## Overview
This cheatsheet provides a quick reference for Python syntax used in the PyDE curriculum. Python is a versatile, industry-standard programming language known for its readability and extensive ecosystem.

## Basic Structure

### Program Structure
```python
# Program Name
# Description of what the program does

# Variable declarations
# Main program logic

if __name__ == "__main__":
    # Main execution
```

### Comments
```python
# Single line comment
"""
Multi-line comment
block
"""
```

## Variables and Data Types

### Variable Declaration
```python
variable_name = value
```

### Common Data Types
- `int` - Whole numbers
- `float` - Decimal numbers
- `str` - Text
- `bool` - True/False
- `list` - Ordered collections
- `dict` - Key-value pairs
- `tuple` - Immutable sequences
- `set` - Unordered unique collections
- `None` - Null/undefined value

### Variable Assignment
```python
number = 42
price = 19.99
name = "John"
flag = True
my_list = []
my_dict = {}
```

## Input and Output

### Input
```python
input_string = input()                    # Read a line
number = int(input())                     # Read a number
float_num = float(input())                # Read a float
name = input("Enter your name: ")         # Prompted input
```

### Output
```python
print("Hello, World!")
print("The result is:", result)
print(f"The result is: {result}")         # f-string
print("No newline", end="")
```

### Formatted Output
```python
print("Price: {:.2f}".format(price))
print("Name: {}, Age: {}".format(name, age))
print(f"Name: {name}, Age: {age}")        # f-string
```

## Control Structures

### If Statements
```python
if condition:
    # statements
```

### If-Else Statements
```python
if condition:
    # statements
else:
    # statements
```

### If-Else If-Else
```python
if condition1:
    # statements
elif condition2:
    # statements
else:
    # statements
```

## Loops

### For Loops
```python
# Range loop
for i in range(10):
    # statements

# List iteration
for item in my_list:
    # statements

# Dictionary iteration
for key, value in my_dict.items():
    # statements

# Enumerate
for index, item in enumerate(my_list):
    # statements
```

### While Loops
```python
while condition:
    # statements
```

### Loop Control
```python
break        # Exit loop
continue     # Skip to next iteration
```

## Lists

### List Creation
```python
my_list = [1, 2, 3, 4, 5]
my_list = list(range(5))      # [0, 1, 2, 3, 4]
my_list = [0] * 5             # [0, 0, 0, 0, 0]
```

### List Access
```python
value = my_list[0]            # First element
value = my_list[-1]           # Last element
value = my_list[1:4]          # Slice
value = my_list[::2]          # Step slice
```

### List Operations
```python
my_list.append(value)         # Add to end
my_list.insert(index, value)  # Insert at position
my_list.extend(other_list)    # Extend with another list
my_list.remove(value)         # Remove first occurrence
my_list.pop()                 # Remove and return last
my_list.pop(index)            # Remove and return at index
del my_list[index]            # Delete at index
len(my_list)                  # Get length
```

## Dictionaries

### Dictionary Creation
```python
my_dict = {"name": "John", "age": 25}
my_dict = dict(name="John", age=25)
my_dict = {}
```

### Dictionary Access
```python
value = my_dict["name"]
value = my_dict.get("name", "default")    # With default
```

### Dictionary Operations
```python
my_dict["key"] = value                    # Set value
my_dict.update(other_dict)                # Update with another dict
del my_dict["key"]                        # Delete key
my_dict.keys()                            # Get all keys
my_dict.values()                          # Get all values
my_dict.items()                           # Get key-value pairs
"key" in my_dict                          # Check if key exists
```

## Functions

### Function Definition
```python
def function_name(parameter1, parameter2):
    # statements
    return value

# Default parameters
def function_name(parameter1, parameter2="default"):
    # statements

# Variable arguments
def function_name(*args):
    # statements

# Keyword arguments
def function_name(**kwargs):
    # statements
```

### Function Call
```python
result = function_name(arg1, arg2)
function_name(arg1, arg2)  # No return value needed
```

### Lambda Functions
```python
square = lambda x: x ** 2
result = square(5)
```

## String Operations

### String Length
```python
length = len(string)
```

### String Concatenation
```python
full_name = first_name + " " + last_name
full_name = f"{first_name} {last_name}"   # f-string
```

### String Methods
```python
upper = string.upper()
lower = string.lower()
capitalized = string.capitalize()
title = string.title()
stripped = string.strip()
replaced = string.replace("old", "new")
split_list = string.split()
joined = " ".join(list_of_strings)
```

### String Comparison
```python
if string1 == string2:
    # strings are equal

if string1 < string2:
    # string1 comes before string2
```

## Mathematical Operations

### Basic Operators
- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division
- `//` Integer division
- `%` Modulo (remainder)
- `**` Exponentiation
- `-` Unary minus

### Mathematical Functions
```python
import math

abs_val = abs(number)                     # Absolute value
floor_val = math.floor(number)            # Floor
ceil_val = math.ceil(number)              # Ceiling
sqrt_val = math.sqrt(number)              # Square root
random_val = random.random()              # Random number (0-1)
random_val = random.randint(min, max)     # Random integer
max_val = max(a, b, c)                    # Maximum
min_val = min(a, b, c)                    # Minimum
```

## Logical Operators

### Comparison Operators
- `==` Equal to
- `!=` Not equal to
- `<` Less than
- `>` Greater than
- `<=` Less than or equal to
- `>=` Greater than or equal to
- `is` Identity
- `in` Membership

### Logical Operators
- `and` Logical AND
- `or` Logical OR
- `not` Logical NOT

### Truth Values
- `False`, `None`, `0`, `""`, `[]`, `{}` are false
- Everything else is true

## File Operations

### File Reading
```python
with open("filename.txt", "r") as file:
    content = file.read()

# Read lines
with open("filename.txt", "r") as file:
    for line in file:
        print(line.strip())
```

### File Writing
```python
with open("filename.txt", "w") as file:
    file.write("Hello, World!")
```

### File Appending
```python
with open("filename.txt", "a") as file:
    file.write("New line\n")
```

## Error Handling

### Try-Except
```python
try:
    # code that might raise an error
except Exception as error:
    # handle the error
finally:
    # always executed
```

### Raise Exceptions
```python
raise Exception("This is an error message")
raise ValueError("Invalid value")
```

## Object-Oriented Programming

### Class Definition
```python
class MyClass:
    def __init__(self, parameter):
        self.instance_variable = parameter
    
    def instance_method(self):
        return self.instance_variable
    
    @classmethod
    def class_method(cls):
        # class method
        pass
    
    @staticmethod
    def static_method():
        # static method
        pass
```

### Object Creation
```python
object = MyClass("parameter")
result = object.instance_method()
```

### Inheritance
```python
class ChildClass(ParentClass):
    def __init__(self):
        super().__init__()  # Call parent constructor
```

## List Comprehensions

### Basic Comprehension
```python
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]
```

### Dictionary Comprehension
```python
squares_dict = {x: x**2 for x in range(5)}
```

### Set Comprehension
```python
unique_squares = {x**2 for x in range(10)}
```

## Common Patterns

### Input Validation
```python
while True:
    try:
        number = int(input("Enter a positive number: "))
        if number > 0:
            break
        print("Number must be positive.")
    except ValueError:
        print("Invalid input. Please enter a number.")
```

### List Iteration
```python
# Basic iteration
for item in my_list:
    print(item)

# With index
for index, item in enumerate(my_list):
    print(f"{index}: {item}")

# List comprehension
doubled = [item * 2 for item in my_list]

# Filter
filtered = [item for item in my_list if item > 5]
```

### Dictionary Iteration
```python
for key, value in my_dict.items():
    print(f"{key}: {value}")

for key in my_dict.keys():
    print(key)

for value in my_dict.values():
    print(value)
```

### Finding Maximum/Minimum
```python
max_value = max(my_list)
min_value = min(my_list)
max_value = max(my_list, key=len)  # By length
```

### Menu System
```python
while True:
    print("1. Option One")
    print("2. Option Two")
    print("3. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        # Handle option 1
        pass
    elif choice == "2":
        # Handle option 2
        pass
    elif choice == "3":
        break
    else:
        print("Invalid choice")
```

## Functional Programming Features

### Map, Filter, Reduce
```python
from functools import reduce

# Map
doubled = list(map(lambda x: x * 2, my_list))

# Filter
evens = list(filter(lambda x: x % 2 == 0, my_list))

# Reduce
total = reduce(lambda x, y: x + y, my_list, 0)
```

### Generators
```python
def number_generator(n):
    for i in range(n):
        yield i

for num in number_generator(5):
    print(num)
```

## Best Practices

1. **Use meaningful variable names** with underscores
2. **Add comments** to explain complex logic
3. **Validate all user inputs**
4. **Use appropriate data types**
5. **Handle errors gracefully**
6. **Keep functions focused and small**
7. **Use consistent indentation (4 spaces)**
8. **Test with different inputs**

## Common Mistakes to Avoid

1. **Forgetting colons** (if, def, class, etc.)
2. **Array index out of bounds** (Python lists are 0-indexed)
3. **Infinite loops**
4. **Not initializing variables**
5. **Mutable vs immutable confusion**
6. **Missing parentheses in expressions**
7. **Not closing files** (use `with` statements)

## Conversion from Ruby

### Ruby to Python
```ruby
array.each do |item|
    puts item
end
```

Becomes:
```python
for item in array:
    print(item)
```

### Variable Declaration
```ruby
array = []
```

Becomes:
```python
array = []
```

### Function Definition
```ruby
def add(a, b)
  a + b
end
```

Becomes:
```python
def add(a, b):
    return a + b
```

---

© 2025 Chuck Finch - Fragillidae Software 