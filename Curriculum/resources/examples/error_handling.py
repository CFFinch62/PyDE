# ============================================================================
# ERROR HANDLING
# ============================================================================
# This program demonstrates exception handling and error management
# Shows: Try-except blocks, exception types, error recovery
# ============================================================================
import time

def main():
    print("=== Error Handling Demonstration ===")
    print("This program demonstrates various error handling techniques")
    print()
    
    # Demonstrate basic error handling
    print("=== Basic Error Handling ===")
    demonstrate_basic_error_handling()
    
    # Demonstrate different exception types
    print("\n=== Exception Types ===")
    demonstrate_exception_types()
    
    # Demonstrate error recovery
    print("\n=== Error Recovery ===")
    demonstrate_error_recovery()
    
    # Demonstrate custom exceptions
    print("\n=== Custom Exceptions ===")
    demonstrate_custom_exceptions()
    
    # Demonstrate context managers
    print("\n=== Context Managers ===")
    demonstrate_context_managers()
    
    # Demonstrate logging errors
    print("\n=== Error Logging ===")
    demonstrate_error_logging()
    
    print()
    print("Error handling demonstration complete!")

def demonstrate_basic_error_handling():
    """Demonstrate basic try-except error handling"""
    print("1. Basic try-except:")
    
    try:
        result = 10 / 0
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("  Error: Division by zero!")
    
    print("\n2. Try-except with else and finally:")
    
    try:
        number = int(input("Enter a number: "))
        result = 100 / number
    except ValueError:
        print("  Error: Invalid input! Please enter a valid number.")
    except ZeroDivisionError:
        print("  Error: Cannot divide by zero!")
    else:
        print(f"  Result: {result}")
    finally:
        print("  This always executes, regardless of errors.")
    
    print("\n3. Catching multiple exceptions:")
    
    test_values = ["abc", "0", "5", ""]
    
    for value in test_values:
        try:
            if not value:
                raise ValueError("Empty value")
            number = int(value)
            result = 100 / number
            print(f"  {value} -> {result}")
        except (ValueError, ZeroDivisionError) as e:
            print(f"  {value} -> Error: {e}")

def demonstrate_exception_types():
    """Demonstrate different types of exceptions"""
    print("1. ValueError:")
    try:
        age = int("not_a_number")
    except ValueError as e:
        print(f"  ValueError: {e}")
    
    print("\n2. TypeError:")
    try:
        result = "hello" + 123
    except TypeError as e:
        print(f"  TypeError: {e}")
    
    print("\n3. IndexError:")
    try:
        numbers = [1, 2, 3]
        print(numbers[10])
    except IndexError as e:
        print(f"  IndexError: {e}")
    
    print("\n4. KeyError:")
    try:
        person = {"name": "John", "age": 30}
        print(person["city"])
    except KeyError as e:
        print(f"  KeyError: {e}")
    
    print("\n5. FileNotFoundError:")
    try:
        with open("nonexistent_file.txt", "r") as f:
            content = f.read()
    except FileNotFoundError as e:
        print(f"  FileNotFoundError: {e}")
    
    print("\n6. AttributeError:")
    try:
        text = "Hello"
        text.append("World")
    except AttributeError as e:
        print(f"  AttributeError: {e}")
    
    print("\n7. ImportError:")
    try:
        import mathy
    except ImportError as e:
        print(f"  ImportError: {e}")

def demonstrate_error_recovery():
    """Demonstrate error recovery techniques"""
    print("1. Retry mechanism:")
    
    def divide_with_retry(a, b, max_attempts=3):
        for attempt in range(max_attempts):
            try:
                return a / b
            except ZeroDivisionError:
                if attempt < max_attempts - 1:
                    print(f"  Attempt {attempt + 1} failed. Retrying...")
                    b = float(input("Enter a non-zero number: "))
                else:
                    print("  All attempts failed. Using default value.")
                    return 0
    
    result = divide_with_retry(10, 0)
    print(f"  Final result: {result}")
    
    print("\n2. Fallback values:")
    
    def safe_get_value(data, key, default=None):
        try:
            return data[key]
        except (KeyError, TypeError):
            return default
    
    test_data = {"name": "John", "age": 30}
    print(f"  Name: {safe_get_value(test_data, 'name', 'Unknown')}")
    print(f"  City: {safe_get_value(test_data, 'city', 'Unknown')}")
    print(f"  Invalid: {safe_get_value(None, 'key', 'Default')}")
    
    print("\n3. Input validation with recovery:")
    
    def get_valid_number(prompt, min_val=None, max_val=None):
        while True:
            try:
                value = float(input(prompt))
                if min_val is not None and value < min_val:
                    print(f"  Value must be at least {min_val}")
                    continue
                if max_val is not None and value > max_val:
                    print(f"  Value must be at most {max_val}")
                    continue
                return value
            except ValueError:
                print("  Invalid input! Please enter a number.")
    
    # Uncomment to test interactive input
    # number = get_valid_number("Enter a number between 1 and 10: ", 1, 10)
    # print(f"  Valid number: {number}")

def demonstrate_custom_exceptions():
    """Demonstrate custom exception classes"""
    print("1. Custom exception class:")
    
    class ValidationError(Exception):
        """Custom exception for validation errors"""
        def __init__(self, message, field=None):
            self.message = message
            self.field = field
            super().__init__(self.message)
    
    class InsufficientFundsError(Exception):
        """Custom exception for insufficient funds"""
        def __init__(self, balance, amount):
            self.balance = balance
            self.amount = amount
            self.message = f"Insufficient funds. Balance: ${balance}, Required: ${amount}"
            super().__init__(self.message)
    
    print("2. Using custom exceptions:")
    
    def validate_age(age):
        if age < 0:
            raise ValidationError("Age cannot be negative", "age")
        if age > 150:
            raise ValidationError("Age seems unrealistic", "age")
        return True
    
    def withdraw_money(balance, amount):
        if amount > balance:
            raise InsufficientFundsError(balance, amount)
        return balance - amount
    
    # Test validation
    test_ages = [-5, 25, 200]
    for age in test_ages:
        try:
            validate_age(age)
            print(f"  Age {age}: Valid")
        except ValidationError as e:
            print(f"  Age {age}: {e.message} (field: {e.field})")
    
    # Test withdrawal
    test_withdrawals = [(100, 50), (100, 150), (50, 25)]
    for balance, amount in test_withdrawals:
        try:
            new_balance = withdraw_money(balance, amount)
            print(f"  Withdrawal ${amount} from ${balance}: New balance ${new_balance}")
        except InsufficientFundsError as e:
            print(f"  Withdrawal ${amount} from ${balance}: {e.message}")

def demonstrate_context_managers():
    """Demonstrate context managers for resource management"""
    print("1. File handling with context manager:")
    
    try:
        with open("test_file.txt", "w") as f:
            f.write("Hello, World!\n")
            f.write("This is a test file.\n")
        print("  File written successfully")
        
        with open("test_file.txt", "r") as f:
            content = f.read()
            print(f"  File content:\n{content}")
            
    except IOError as e:
        print(f"  File error: {e}")
    
    print("\n2. Custom context manager:")
    
    class Timer:
        """Context manager for timing code execution"""
        def __init__(self, name):
            self.name = name
        
        def __enter__(self):
            import time
            self.start_time = time.time()
            print(f"  Starting {self.name}...")
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            import time
            self.end_time = time.time()
            self.duration = self.end_time - self.start_time
            print(f"  {self.name} completed in {self.duration:.4f} seconds")
            
            # Return False to propagate exceptions, True to suppress them
            return False
    
    with Timer("calculation"):
        # Simulate some work
        import time
        time.sleep(0.1)
        result = sum(range(1000))
        print(f"  Calculation result: {result}")

def demonstrate_error_logging():
    """Demonstrate error logging techniques"""
    print("1. Basic error logging:")
    
    import logging
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('error_log.txt'),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    
    def risky_operation():
        try:
            # Simulate a risky operation
            import random
            if random.random() < 0.5:
                raise ValueError("Random error occurred")
            return "Operation successful"
        except Exception as e:
            logger.error(f"Error in risky operation: {e}")
            return None
    
    # Test the risky operation
    for i in range(3):
        result = risky_operation()
        if result:
            logger.info(f"Operation {i + 1}: {result}")
        else:
            logger.warning(f"Operation {i + 1}: Failed")
    
    print("\n2. Structured error handling:")
    
    class ErrorHandler:
        """Class for structured error handling"""
        
        def __init__(self):
            self.error_count = 0
            self.errors = []
        
        def handle_operation(self, operation_name, operation_func, *args, **kwargs):
            try:
                result = operation_func(*args, **kwargs)
                logger.info(f"{operation_name}: Success")
                return result
            except Exception as e:
                self.error_count += 1
                error_info = {
                    'operation': operation_name,
                    'error': str(e),
                    'type': type(e).__name__,
                    'timestamp': time.time()
                }
                self.errors.append(error_info)
                logger.error(f"{operation_name}: {e}")
                return None
        
        def get_error_summary(self):
            return {
                'total_errors': self.error_count,
                'errors': self.errors
            }
    
    handler = ErrorHandler()
    
    # Test various operations
    handler.handle_operation("Division", lambda: 10 / 0)
    handler.handle_operation("String to int", lambda: int("abc"))
    handler.handle_operation("List access", lambda: [1, 2, 3][10])
    handler.handle_operation("Valid operation", lambda: "success")
    
    summary = handler.get_error_summary()
    print(f"  Error summary: {summary['total_errors']} errors occurred")

def demonstrate_advanced_error_handling():
    """Demonstrate advanced error handling techniques"""
    print("\n=== Advanced Error Handling ===")
    
    print("1. Exception chaining:")
    
    try:
        try:
            result = int("abc")
        except ValueError as e:
            raise RuntimeError("Failed to process input") from e
    except RuntimeError as e:
        print(f"  Caught: {e}")
        print(f"  Original error: {e.__cause__}")
    
    print("\n2. Exception groups (Python 3.11+):")
    
    def multiple_operations():
        errors = []
        
        # Operation 1
        try:
            result1 = 10 / 0
        except ZeroDivisionError as e:
            errors.append(e)
        
        # Operation 2
        try:
            result2 = int("abc")
        except ValueError as e:
            errors.append(e)
        
        # Operation 3
        try:
            result3 = [1, 2, 3][10]
        except IndexError as e:
            errors.append(e)
        
        if errors:
            raise ExceptionGroup("Multiple errors occurred", errors)
        
        return [result1, result2, result3]
    
    try:
        results = multiple_operations()
        print(f"  Results: {results}")
    except ExceptionGroup as eg:
        print(f"  Caught exception group with {len(eg.exceptions)} errors:")
        for i, exc in enumerate(eg.exceptions, 1):
            print(f"    Error {i}: {type(exc).__name__}: {exc}")
    
    print("\n3. Error recovery strategies:")
    
    class ErrorRecovery:
        """Class demonstrating different error recovery strategies"""
        
        @staticmethod
        def retry_strategy(func, max_attempts=3, delay=1):
            """Retry a function with exponential backoff"""
            import time
            
            for attempt in range(max_attempts):
                try:
                    return func()
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise e
                    print(f"  Attempt {attempt + 1} failed: {e}")
                    time.sleep(delay * (2 ** attempt))
        
        @staticmethod
        def circuit_breaker(func, failure_threshold=3, timeout=60):
            """Circuit breaker pattern"""
            import time
            
            if not hasattr(func, '_failure_count'):
                func._failure_count = 0
                func._last_failure_time = 0
            
            # Check if circuit is open
            if (func._failure_count >= failure_threshold and 
                time.time() - func._last_failure_time < timeout):
                raise Exception("Circuit breaker is open")
            
            try:
                result = func()
                # Reset failure count on success
                func._failure_count = 0
                return result
            except Exception as e:
                func._failure_count += 1
                func._last_failure_time = time.time()
                raise e

if __name__ == "__main__":
    main()
    print()
    demonstrate_advanced_error_handling()

# ============================================================================
# EXPECTED OUTPUT:
# === Error Handling Demonstration ===
# This program demonstrates various error handling techniques
#
# === Basic Error Handling ===
# 1. Basic try-except:
#   Error: Division by zero!
#
# 2. Try-except with else and finally:
# Enter a number: 5
#   Result: 20.0
#   This always executes, regardless of errors.
#
# 3. Catching multiple exceptions:
#   abc -> Error: invalid literal for int() with base 10: 'abc'
#   Error: division by zero
#   5 -> 20.0
#   Error: Empty value
#
# === Exception Types ===
# 1. ValueError:
#   ValueError: invalid literal for int() with base 10: 'not_a_number'
#
# 2. TypeError:
#   TypeError: can only concatenate str (not "int") to str
#
# 3. IndexError:
#   IndexError: list index out of range
#
# 4. KeyError:
#   KeyError: 'city'
#
# 5. FileNotFoundError:
#   FileNotFoundError: [Errno 2] No such file or directory: 'nonexistent_file.txt'
#
# 6. AttributeError:
#   AttributeError: 'str' object has no attribute 'append'
#
# 7. ImportError:
#   ImportError: No module named 'nonexistent_module'
#
# === Error Recovery ===
# 1. Retry mechanism:
#   Attempt 1 failed. Retrying...
# Enter a non-zero number: 5
#   Final result: 20.0
#
# 2. Fallback values:
#   Name: John
#   City: Unknown
#   Invalid: Default
#
# 3. Input validation with recovery:
#   (Interactive input would be tested here)
#
# === Custom Exceptions ===
# 1. Custom exception class:
# 2. Using custom exceptions:
#   Age -5: Age cannot be negative (field: age)
#   Age 25: Valid
#   Age 200: Age seems unrealistic (field: age)
#   Withdrawal $50 from $100: New balance $50
#   Withdrawal $150 from $100: Insufficient funds. Balance: $100, Required: $150
#   Withdrawal $25 from $50: New balance $25
#
# === Context Managers ===
# 1. File handling with context manager:
#   File written successfully
#   File content:
# Hello, World!
# This is a test file.
#
# 2. Custom context manager:
#   Starting calculation...
#   Calculation result: 499500
#   calculation completed in 0.1001 seconds
#
# === Error Logging ===
# 1. Basic error logging:
#   2023-12-25 14:30:15,123 - INFO - Operation 1: Operation successful
#   2023-12-25 14:30:15,124 - ERROR - Error in risky operation: Random error occurred
#   2023-12-25 14:30:15,125 - WARNING - Operation 2: Failed
#   2023-12-25 14:30:15,126 - INFO - Operation 3: Operation successful
#
# 2. Structured error handling:
#   2023-12-25 14:30:15,127 - ERROR - Division: division by zero
#   2023-12-25 14:30:15,128 - ERROR - String to int: invalid literal for int() with base 10: 'abc'
#   2023-12-25 14:30:15,129 - ERROR - List access: list index out of range
#   2023-12-25 14:30:15,130 - INFO - Valid operation: Success
#   Error summary: 3 errors occurred
#
# Error handling demonstration complete!
#
# === Advanced Error Handling ===
# 1. Exception chaining:
#   Caught: Failed to process input
#   Original error: invalid literal for int() with base 10: 'abc'
#
# 2. Exception groups (Python 3.11+):
#   Caught exception group with 3 errors:
#     Error 1: ZeroDivisionError: division by zero
#     Error 2: ValueError: invalid literal for int() with base 10: 'abc'
#     Error 3: IndexError: list index out of range
#
# 3. Error recovery strategies:
#   (Demonstration of retry and circuit breaker patterns)
# ============================================================================ 