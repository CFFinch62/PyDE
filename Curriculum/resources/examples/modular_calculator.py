# ============================================================================
# MODULAR CALCULATOR
# ============================================================================
# This program demonstrates modular programming and calculator functionality
# Shows: Modular design, function organization, calculator operations
# ============================================================================

def main():
    print("=== Modular Calculator ===")
    print("This program demonstrates modular programming with a calculator")
    print()
    
    # Initialize calculator
    calculator = Calculator()
    
    # Main calculator loop
    while True:
        print("\n=== Calculator Menu ===")
        print("1. Basic Operations")
        print("2. Scientific Operations")
        print("3. Memory Operations")
        print("4. History")
        print("5. Settings")
        print("6. Exit")
        
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                basic_operations_menu(calculator)
            elif choice == '2':
                scientific_operations_menu(calculator)
            elif choice == '3':
                memory_operations_menu(calculator)
            elif choice == '4':
                history_menu(calculator)
            elif choice == '5':
                settings_menu(calculator)
            elif choice == '6':
                print("Thank you for using the Modular Calculator!")
                break
            else:
                print("Invalid choice! Please enter a number between 1 and 6.")
                
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

def basic_operations_menu(calculator):
    """Handle basic arithmetic operations"""
    print("\n=== Basic Operations ===")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (**)")
    print("6. Modulo (%)")
    print("7. Back to main menu")
    
    try:
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '7':
            return
        
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print("Invalid choice!")
            return
        
        # Get operands
        num1 = get_number_input("Enter first number: ")
        num2 = get_number_input("Enter second number: ")
        
        # Perform operation
        if choice == '1':
            result = calculator.add(num1, num2)
            operation = f"{num1} + {num2}"
        elif choice == '2':
            result = calculator.subtract(num1, num2)
            operation = f"{num1} - {num2}"
        elif choice == '3':
            result = calculator.multiply(num1, num2)
            operation = f"{num1} * {num2}"
        elif choice == '4':
            result = calculator.divide(num1, num2)
            operation = f"{num1} / {num2}"
        elif choice == '5':
            result = calculator.power(num1, num2)
            operation = f"{num1} ** {num2}"
        elif choice == '6':
            result = calculator.modulo(num1, num2)
            operation = f"{num1} % {num2}"
        
        # Display result
        if result is not None:
            print(f"\nResult: {operation} = {result}")
            calculator.add_to_history(operation, result)
        else:
            print("\nError: Invalid operation!")
            
    except ValueError:
        print("Invalid input! Please enter valid numbers.")
    except Exception as e:
        print(f"An error occurred: {e}")

def scientific_operations_menu(calculator):
    """Handle scientific operations"""
    print("\n=== Scientific Operations ===")
    print("1. Square Root")
    print("2. Square")
    print("3. Cube")
    print("4. Factorial")
    print("5. Sine")
    print("6. Cosine")
    print("7. Tangent")
    print("8. Natural Logarithm")
    print("9. Base-10 Logarithm")
    print("10. Back to main menu")
    
    try:
        choice = input("\nEnter your choice (1-10): ").strip()
        
        if choice == '10':
            return
        
        if choice not in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
            print("Invalid choice!")
            return
        
        # Get operand
        num = get_number_input("Enter number: ")
        
        # Perform operation
        if choice == '1':
            result = calculator.sqrt(num)
            operation = f"√{num}"
        elif choice == '2':
            result = calculator.square(num)
            operation = f"{num}²"
        elif choice == '3':
            result = calculator.cube(num)
            operation = f"{num}³"
        elif choice == '4':
            result = calculator.factorial(num)
            operation = f"{num}!"
        elif choice == '5':
            result = calculator.sin(num)
            operation = f"sin({num})"
        elif choice == '6':
            result = calculator.cos(num)
            operation = f"cos({num})"
        elif choice == '7':
            result = calculator.tan(num)
            operation = f"tan({num})"
        elif choice == '8':
            result = calculator.ln(num)
            operation = f"ln({num})"
        elif choice == '9':
            result = calculator.log10(num)
            operation = f"log10({num})"
        
        # Display result
        if result is not None:
            print(f"\nResult: {operation} = {result}")
            calculator.add_to_history(operation, result)
        else:
            print("\nError: Invalid operation!")
            
    except ValueError:
        print("Invalid input! Please enter a valid number.")
    except Exception as e:
        print(f"An error occurred: {e}")

def memory_operations_menu(calculator):
    """Handle memory operations"""
    print("\n=== Memory Operations ===")
    print("1. Store in Memory")
    print("2. Recall from Memory")
    print("3. Clear Memory")
    print("4. Memory Add")
    print("5. Memory Subtract")
    print("6. Show Memory")
    print("7. Back to main menu")
    
    try:
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '7':
            return
        
        if choice == '1':
            num = get_number_input("Enter number to store: ")
            calculator.store_memory(num)
            print(f"Stored {num} in memory")
        elif choice == '2':
            result = calculator.recall_memory()
            if result is not None:
                print(f"Memory value: {result}")
            else:
                print("Memory is empty")
        elif choice == '3':
            calculator.clear_memory()
            print("Memory cleared")
        elif choice == '4':
            num = get_number_input("Enter number to add to memory: ")
            result = calculator.memory_add(num)
            if result is not None:
                print(f"Memory updated: {result}")
            else:
                print("Memory is empty")
        elif choice == '5':
            num = get_number_input("Enter number to subtract from memory: ")
            result = calculator.memory_subtract(num)
            if result is not None:
                print(f"Memory updated: {result}")
            else:
                print("Memory is empty")
        elif choice == '6':
            calculator.show_memory()
        else:
            print("Invalid choice!")
            
    except ValueError:
        print("Invalid input! Please enter a valid number.")
    except Exception as e:
        print(f"An error occurred: {e}")

def history_menu(calculator):
    """Handle history operations"""
    print("\n=== History ===")
    print("1. Show History")
    print("2. Clear History")
    print("3. Save History to File")
    print("4. Load History from File")
    print("5. Back to main menu")
    
    try:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '5':
            return
        
        if choice == '1':
            calculator.show_history()
        elif choice == '2':
            calculator.clear_history()
            print("History cleared")
        elif choice == '3':
            filename = input("Enter filename to save history: ").strip()
            calculator.save_history(filename)
        elif choice == '4':
            filename = input("Enter filename to load history: ").strip()
            calculator.load_history(filename)
        else:
            print("Invalid choice!")
            
    except Exception as e:
        print(f"An error occurred: {e}")

def settings_menu(calculator):
    """Handle calculator settings"""
    print("\n=== Settings ===")
    print("1. Set Decimal Places")
    print("2. Set Angle Mode (Degrees/Radians)")
    print("3. Show Current Settings")
    print("4. Reset to Defaults")
    print("5. Back to main menu")
    
    try:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '5':
            return
        
        if choice == '1':
            places = input("Enter number of decimal places (0-10): ").strip()
            try:
                places = int(places)
                if 0 <= places <= 10:
                    calculator.set_decimal_places(places)
                    print(f"Decimal places set to {places}")
                else:
                    print("Invalid number of decimal places!")
            except ValueError:
                print("Invalid input!")
        elif choice == '2':
            mode = input("Enter angle mode (degrees/radians): ").strip().lower()
            if mode in ['degrees', 'radians']:
                calculator.set_angle_mode(mode)
                print(f"Angle mode set to {mode}")
            else:
                print("Invalid angle mode!")
        elif choice == '3':
            calculator.show_settings()
        elif choice == '4':
            calculator.reset_settings()
            print("Settings reset to defaults")
        else:
            print("Invalid choice!")
            
    except Exception as e:
        print(f"An error occurred: {e}")

def get_number_input(prompt):
    """Get a number input from user with validation"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

class Calculator:
    """Main calculator class with modular functionality"""
    
    def __init__(self):
        self.memory = None
        self.history = []
        self.settings = {
            'decimal_places': 2,
            'angle_mode': 'degrees'
        }
    
    # Basic Operations
    def add(self, a, b):
        """Add two numbers"""
        return round(a + b, self.settings['decimal_places'])
    
    def subtract(self, a, b):
        """Subtract two numbers"""
        return round(a - b, self.settings['decimal_places'])
    
    def multiply(self, a, b):
        """Multiply two numbers"""
        return round(a * b, self.settings['decimal_places'])
    
    def divide(self, a, b):
        """Divide two numbers"""
        if b == 0:
            print("Error: Division by zero!")
            return None
        return round(a / b, self.settings['decimal_places'])
    
    def power(self, a, b):
        """Raise a to the power of b"""
        return round(a ** b, self.settings['decimal_places'])
    
    def modulo(self, a, b):
        """Calculate a modulo b"""
        if b == 0:
            print("Error: Modulo by zero!")
            return None
        return round(a % b, self.settings['decimal_places'])
    
    # Scientific Operations
    def sqrt(self, a):
        """Calculate square root"""
        if a < 0:
            print("Error: Cannot calculate square root of negative number!")
            return None
        return round(a ** 0.5, self.settings['decimal_places'])
    
    def square(self, a):
        """Calculate square"""
        return round(a ** 2, self.settings['decimal_places'])
    
    def cube(self, a):
        """Calculate cube"""
        return round(a ** 3, self.settings['decimal_places'])
    
    def factorial(self, a):
        """Calculate factorial"""
        if a < 0 or a != int(a):
            print("Error: Factorial is only defined for non-negative integers!")
            return None
        if a == 0 or a == 1:
            return 1
        result = 1
        for i in range(2, int(a) + 1):
            result *= i
        return result
    
    def sin(self, a):
        """Calculate sine"""
        import math
        if self.settings['angle_mode'] == 'degrees':
            a = math.radians(a)
        return round(math.sin(a), self.settings['decimal_places'])
    
    def cos(self, a):
        """Calculate cosine"""
        import math
        if self.settings['angle_mode'] == 'degrees':
            a = math.radians(a)
        return round(math.cos(a), self.settings['decimal_places'])
    
    def tan(self, a):
        """Calculate tangent"""
        import math
        if self.settings['angle_mode'] == 'degrees':
            a = math.radians(a)
        return round(math.tan(a), self.settings['decimal_places'])
    
    def ln(self, a):
        """Calculate natural logarithm"""
        import math
        if a <= 0:
            print("Error: Cannot calculate logarithm of non-positive number!")
            return None
        return round(math.log(a), self.settings['decimal_places'])
    
    def log10(self, a):
        """Calculate base-10 logarithm"""
        import math
        if a <= 0:
            print("Error: Cannot calculate logarithm of non-positive number!")
            return None
        return round(math.log10(a), self.settings['decimal_places'])
    
    # Memory Operations
    def store_memory(self, value):
        """Store value in memory"""
        self.memory = value
    
    def recall_memory(self):
        """Recall value from memory"""
        return self.memory
    
    def clear_memory(self):
        """Clear memory"""
        self.memory = None
    
    def memory_add(self, value):
        """Add value to memory"""
        if self.memory is None:
            return None
        self.memory += value
        return self.memory
    
    def memory_subtract(self, value):
        """Subtract value from memory"""
        if self.memory is None:
            return None
        self.memory -= value
        return self.memory
    
    def show_memory(self):
        """Show current memory value"""
        if self.memory is None:
            print("Memory is empty")
        else:
            print(f"Memory value: {self.memory}")
    
    # History Operations
    def add_to_history(self, operation, result):
        """Add operation and result to history"""
        self.history.append({
            'operation': operation,
            'result': result,
            'timestamp': self.get_timestamp()
        })
    
    def show_history(self):
        """Show calculation history"""
        if not self.history:
            print("No history available")
            return
        
        print("\nCalculation History:")
        print("-" * 50)
        for i, entry in enumerate(self.history, 1):
            print(f"{i}. {entry['operation']} = {entry['result']} ({entry['timestamp']})")
    
    def clear_history(self):
        """Clear calculation history"""
        self.history = []
    
    def save_history(self, filename):
        """Save history to file"""
        try:
            with open(filename, 'w') as f:
                for entry in self.history:
                    f.write(f"{entry['operation']} = {entry['result']} ({entry['timestamp']})\n")
            print(f"History saved to {filename}")
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def load_history(self, filename):
        """Load history from file"""
        try:
            with open(filename, 'r') as f:
                lines = f.readlines()
                self.history = []
                for line in lines:
                    # Simple parsing - in a real application, you'd want more robust parsing
                    if '=' in line:
                        parts = line.strip().split(' = ')
                        if len(parts) == 2:
                            operation = parts[0]
                            result_part = parts[1].split(' (')[0]
                            try:
                                result = float(result_part)
                                self.history.append({
                                    'operation': operation,
                                    'result': result,
                                    'timestamp': self.get_timestamp()
                                })
                            except ValueError:
                                continue
            print(f"History loaded from {filename}")
        except FileNotFoundError:
            print(f"File {filename} not found")
        except Exception as e:
            print(f"Error loading history: {e}")
    
    # Settings Operations
    def set_decimal_places(self, places):
        """Set number of decimal places"""
        self.settings['decimal_places'] = places
    
    def set_angle_mode(self, mode):
        """Set angle mode (degrees or radians)"""
        self.settings['angle_mode'] = mode
    
    def show_settings(self):
        """Show current settings"""
        print("\nCurrent Settings:")
        print(f"Decimal places: {self.settings['decimal_places']}")
        print(f"Angle mode: {self.settings['angle_mode']}")
    
    def reset_settings(self):
        """Reset settings to defaults"""
        self.settings = {
            'decimal_places': 2,
            'angle_mode': 'degrees'
        }
    
    # Utility Methods
    def get_timestamp(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def demonstrate_calculator_features():
    """Demonstrate various calculator features"""
    print("\n=== Calculator Feature Demonstration ===")
    
    calc = Calculator()
    
    # Demonstrate basic operations
    print("1. Basic Operations:")
    print(f"   Addition: 5 + 3 = {calc.add(5, 3)}")
    print(f"   Subtraction: 10 - 4 = {calc.subtract(10, 4)}")
    print(f"   Multiplication: 6 * 7 = {calc.multiply(6, 7)}")
    print(f"   Division: 15 / 3 = {calc.divide(15, 3)}")
    print(f"   Power: 2^8 = {calc.power(2, 8)}")
    print(f"   Modulo: 17 % 5 = {calc.modulo(17, 5)}")
    
    # Demonstrate scientific operations
    print("\n2. Scientific Operations:")
    print(f"   Square root of 16: {calc.sqrt(16)}")
    print(f"   Square of 9: {calc.square(9)}")
    print(f"   Cube of 3: {calc.cube(3)}")
    print(f"   Factorial of 5: {calc.factorial(5)}")
    print(f"   Sine of 30 degrees: {calc.sin(30)}")
    print(f"   Cosine of 60 degrees: {calc.cos(60)}")
    print(f"   Natural log of 10: {calc.ln(10)}")
    
    # Demonstrate memory operations
    print("\n3. Memory Operations:")
    calc.store_memory(42)
    print(f"   Stored 42 in memory")
    print(f"   Memory value: {calc.recall_memory()}")
    calc.memory_add(8)
    print(f"   Added 8 to memory: {calc.recall_memory()}")
    calc.memory_subtract(5)
    print(f"   Subtracted 5 from memory: {calc.recall_memory()}")
    
    # Demonstrate history
    print("\n4. History:")
    calc.add_to_history("5 + 3", 8)
    calc.add_to_history("10 * 2", 20)
    calc.add_to_history("√16", 4)
    print("   Added some calculations to history")
    calc.show_history()

if __name__ == "__main__":
    main()
    print()
    demonstrate_calculator_features()

# ============================================================================
# EXPECTED OUTPUT:
# === Modular Calculator ===
# This program demonstrates modular programming with a calculator
#
# === Calculator Menu ===
# 1. Basic Operations
# 2. Scientific Operations
# 3. Memory Operations
# 4. History
# 5. Settings
# 6. Exit
#
# Enter your choice (1-6): 1
#
# === Basic Operations ===
# 1. Addition (+)
# 2. Subtraction (-)
# 3. Multiplication (*)
# 4. Division (/)
# 5. Power (**)
# 6. Modulo (%)
# 7. Back to main menu
#
# Enter your choice (1-7): 1
# Enter first number: 15
# Enter second number: 7
#
# Result: 15 + 7 = 22
#
# === Calculator Menu ===
# 1. Basic Operations
# 2. Scientific Operations
# 3. Memory Operations
# 4. History
# 5. Settings
# 6. Exit
#
# Enter your choice (1-6): 2
#
# === Scientific Operations ===
# 1. Square Root
# 2. Square
# 3. Cube
# 4. Factorial
# 5. Sine
# 6. Cosine
# 7. Tangent
# 8. Natural Logarithm
# 9. Base-10 Logarithm
# 10. Back to main menu
#
# Enter your choice (1-10): 1
# Enter number: 25
#
# Result: √25 = 5.0
#
# === Calculator Menu ===
# 1. Basic Operations
# 2. Scientific Operations
# 3. Memory Operations
# 4. History
# 5. Settings
# 6. Exit
#
# Enter your choice (1-6): 3
#
# === Memory Operations ===
# 1. Store in Memory
# 2. Recall from Memory
# 3. Clear Memory
# 4. Memory Add
# 5. Memory Subtract
# 6. Show Memory
# 7. Back to main menu
#
# Enter your choice (1-7): 1
# Enter number to store: 42
# Stored 42 in memory
#
# === Calculator Menu ===
# 1. Basic Operations
# 2. Scientific Operations
# 3. Memory Operations
# 4. History
# 5. Settings
# 6. Exit
#
# Enter your choice (1-6): 4
#
# === History ===
# 1. Show History
# 2. Clear History
# 3. Save History to File
# 4. Load History from File
# 5. Back to main menu
#
# Enter your choice (1-5): 1
#
# Calculation History:
# --------------------------------------------------
# 1. 15 + 7 = 22 (2023-12-25 14:30:15)
# 2. √25 = 5.0 (2023-12-25 14:30:25)
#
# === Calculator Menu ===
# 1. Basic Operations
# 2. Scientific Operations
# 3. Memory Operations
# 4. History
# 5. Settings
# 6. Exit
#
# Enter your choice (1-6): 6
# Thank you for using the Modular Calculator!
#
# === Calculator Feature Demonstration ===
# 1. Basic Operations:
#    Addition: 5 + 3 = 8
#    Subtraction: 10 - 4 = 6
#    Multiplication: 6 * 7 = 42
#    Division: 15 / 3 = 5.0
#    Power: 2^8 = 256
#    Modulo: 17 % 5 = 2
#
# 2. Scientific Operations:
#    Square root of 16: 4.0
#    Square of 9: 81
#    Cube of 3: 27
#    Factorial of 5: 120
#    Sine of 30 degrees: 0.5
#    Cosine of 60 degrees: 0.5
#    Natural log of 10: 2.3
#
# 3. Memory Operations:
#    Stored 42 in memory
#    Memory value: 42
#    Added 8 to memory: 50
#    Subtracted 5 from memory: 45
#
# 4. History:
#    Added some calculations to history
#
# Calculation History:
# --------------------------------------------------
# 1. 5 + 3 = 8 (2023-12-25 14:30:35)
# 2. 10 * 2 = 20 (2023-12-25 14:30:35)
# 3. √16 = 4.0 (2023-12-25 14:30:35)
# ============================================================================ 