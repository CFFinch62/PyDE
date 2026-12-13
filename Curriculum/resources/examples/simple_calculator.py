# ============================================================================
# SIMPLE CALCULATOR
# ============================================================================
# This program demonstrates basic arithmetic operations with input validation
# Shows: INPUT/OUTPUT, IF-THEN-ELSE, error handling, exception handling
# ============================================================================

def main():
    print("=== Simple Calculator ===")
    print("This program performs basic arithmetic operations")
    print()

    while True:
        try:
            # Get first number
            num1 = float(input("Enter first number: "))
            
            # Get operation
            operation = input("Enter operation (+, -, *, /, ^): ")
            
            # Get second number
            num2 = float(input("Enter second number: "))
            
            # Perform calculation based on operation
            if operation == "+":
                result = num1 + num2
                print(f"{num1:.2f} + {num2:.2f} = {result:.2f}")
            elif operation == "-":
                result = num1 - num2
                print(f"{num1:.2f} - {num2:.2f} = {result:.2f}")
            elif operation == "*":
                result = num1 * num2
                print(f"{num1:.2f} * {num2:.2f} = {result:.2f}")
            elif operation == "/":
                if num2 != 0:
                    result = num1 / num2
                    print(f"{num1:.2f} / {num2:.2f} = {result:.2f}")
                else:
                    print("Error: Division by zero!")
            elif operation == "^":
                result = num1 ** num2
                print(f"{num1:.2f} ^ {num2:.2f} = {result:.2f}")
            else:
                print("Error: Invalid operation!")
            
            print()
            response = input("Continue? (y/n): ")
            if response.lower() != 'y':
                break
            print()
            
        except ValueError:
            print("Error: Invalid number!")
            print()
        except Exception as e:
            print(f"Error: {e}")
            print()

    print("Thank you for using Simple Calculator!")

if __name__ == "__main__":
    main()

# ============================================================================
# EXPECTED OUTPUT:
# === Simple Calculator ===
# This program performs basic arithmetic operations
#
# Enter first number: 15
# Enter operation (+, -, *, /, ^): +
# Enter second number: 7
# 15.00 + 7.00 = 22.00
#
# Continue? (y/n): n
#
# Thank you for using Simple Calculator!
# ============================================================================ 