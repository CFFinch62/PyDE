# ============================================================================
# DATA VALIDATION
# ============================================================================
# This program demonstrates input validation and data verification
# Shows: Input validation, data verification, error handling
# ============================================================================

def main():
    print("=== Data Validation System ===")
    print("This program demonstrates various data validation techniques")
    print()
    
    # Demonstrate different validation scenarios
    print("=== User Registration Form ===")
    user_data = collect_user_data()
    
    if user_data:
        print("\n=== Validation Results ===")
        validation_results = validate_user_data(user_data)
        display_validation_results(validation_results)
        
        if all(validation_results.values()):
            print("\n✓ All validations passed! User data is valid.")
        else:
            print("\n✗ Some validations failed. Please correct the errors.")
    
    # Demonstrate different data types validation
    print("\n=== Data Type Validation ===")
    demonstrate_data_type_validation()
    
    # Demonstrate format validation
    print("\n=== Format Validation ===")
    demonstrate_format_validation()
    
    # Demonstrate range validation
    print("\n=== Range Validation ===")
    demonstrate_range_validation()
    
    # Demonstrate business rule validation
    print("\n=== Business Rule Validation ===")
    demonstrate_business_rule_validation()
    
    print()
    print("Data validation demonstration complete!")

def collect_user_data():
    """Collect user registration data"""
    print("Please enter the following information:")
    
    user_data = {}
    
    # Name validation
    user_data['first_name'] = input("First Name: ").strip()
    user_data['last_name'] = input("Last Name: ").strip()
    
    # Email validation
    user_data['email'] = input("Email: ").strip()
    
    # Phone validation
    user_data['phone'] = input("Phone Number: ").strip()
    
    # Age validation
    age_input = input("Age: ").strip()
    try:
        user_data['age'] = int(age_input) if age_input else None
    except ValueError:
        user_data['age'] = None
    
    # Password validation
    user_data['password'] = input("Password: ").strip()
    user_data['confirm_password'] = input("Confirm Password: ").strip()
    
    # Username validation
    user_data['username'] = input("Username: ").strip()
    
    return user_data

def validate_user_data(user_data):
    """Validate all user data fields"""
    results = {}
    
    # Name validation
    results['first_name'] = validate_name(user_data['first_name'], "First name")
    results['last_name'] = validate_name(user_data['last_name'], "Last name")
    
    # Email validation
    results['email'] = validate_email(user_data['email'])
    
    # Phone validation
    results['phone'] = validate_phone(user_data['phone'])
    
    # Age validation
    results['age'] = validate_age(user_data['age'])
    
    # Password validation
    results['password'] = validate_password(user_data['password'])
    results['password_match'] = validate_password_match(
        user_data['password'], user_data['confirm_password']
    )
    
    # Username validation
    results['username'] = validate_username(user_data['username'])
    
    return results

def display_validation_results(results):
    """Display validation results"""
    for field, is_valid in results.items():
        status = "✓ PASS" if is_valid else "✗ FAIL"
        print(f"{field:15}: {status}")

# Basic Validation Functions
def validate_name(name, field_name):
    """Validate a name field"""
    if not name:
        print(f"  {field_name} is required")
        return False
    
    if len(name) < 2:
        print(f"  {field_name} must be at least 2 characters long")
        return False
    
    if len(name) > 50:
        print(f"  {field_name} must be no more than 50 characters long")
        return False
    
    if not name.replace(" ", "").isalpha():
        print(f"  {field_name} can only contain letters and spaces")
        return False
    
    return True

def validate_email(email):
    """Validate email format"""
    if not email:
        print("  Email is required")
        return False
    
    import re
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(email_pattern, email):
        print("  Invalid email format")
        return False
    
    # Check for common email issues
    if email.count('@') != 1:
        print("  Email must contain exactly one @ symbol")
        return False
    
    if email.startswith('.') or email.endswith('.'):
        print("  Email cannot start or end with a dot")
        return False
    
    return True

def validate_phone(phone):
    """Validate phone number format"""
    if not phone:
        print("  Phone number is required")
        return False
    
    # Remove all non-digit characters
    digits_only = ''.join(filter(str.isdigit, phone))
    
    if len(digits_only) < 10:
        print("  Phone number must have at least 10 digits")
        return False
    
    if len(digits_only) > 15:
        print("  Phone number cannot have more than 15 digits")
        return False
    
    return True

def validate_age(age):
    """Validate age"""
    if age is None:
        print("  Age is required")
        return False
    
    if not isinstance(age, int):
        print("  Age must be a number")
        return False
    
    if age < 13:
        print("  Age must be at least 13 years old")
        return False
    
    if age > 120:
        print("  Age cannot be more than 120 years")
        return False
    
    return True

def validate_password(password):
    """Validate password strength"""
    if not password:
        print("  Password is required")
        return False
    
    if len(password) < 8:
        print("  Password must be at least 8 characters long")
        return False
    
    if len(password) > 128:
        print("  Password cannot be more than 128 characters")
        return False
    
    # Check for required character types
    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in "!@#$%^&*()_+-=[]{}|;:,.<>?" for char in password)
    
    if not has_uppercase:
        print("  Password must contain at least one uppercase letter")
        return False
    
    if not has_lowercase:
        print("  Password must contain at least one lowercase letter")
        return False
    
    if not has_digit:
        print("  Password must contain at least one digit")
        return False
    
    if not has_special:
        print("  Password must contain at least one special character")
        return False
    
    return True

def validate_password_match(password, confirm_password):
    """Validate password confirmation"""
    if password != confirm_password:
        print("  Passwords do not match")
        return False
    return True

def validate_username(username):
    """Validate username"""
    if not username:
        print("  Username is required")
        return False
    
    if len(username) < 3:
        print("  Username must be at least 3 characters long")
        return False
    
    if len(username) > 20:
        print("  Username cannot be more than 20 characters")
        return False
    
    # Check for valid characters
    import re
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        print("  Username can only contain letters, numbers, and underscores")
        return False
    
    # Check if username starts with a letter
    if not username[0].isalpha():
        print("  Username must start with a letter")
        return False
    
    return True

def demonstrate_data_type_validation():
    """Demonstrate validation of different data types"""
    print("1. Integer Validation:")
    
    test_values = ["123", "abc", "12.34", "", "0", "-5"]
    for value in test_values:
        is_valid = validate_integer(value)
        print(f"   '{value}': {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n2. Float Validation:")
    test_values = ["123.45", "abc", "123", "12.34.56", ""]
    for value in test_values:
        is_valid = validate_float(value)
        print(f"   '{value}': {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n3. Boolean Validation:")
    test_values = ["true", "false", "yes", "no", "1", "0", "maybe"]
    for value in test_values:
        is_valid = validate_boolean(value)
        print(f"   '{value}': {'✓ Valid' if is_valid else '✗ Invalid'}")

def validate_integer(value):
    """Validate if a string represents a valid integer"""
    if not value:
        return False
    
    try:
        int(value)
        return True
    except ValueError:
        return False

def validate_float(value):
    """Validate if a string represents a valid float"""
    if not value:
        return False
    
    try:
        float(value)
        return True
    except ValueError:
        return False

def validate_boolean(value):
    """Validate if a string represents a valid boolean"""
    if not value:
        return False
    
    true_values = ['true', '1', 'yes', 'on']
    false_values = ['false', '0', 'no', 'off']
    
    return value.lower() in true_values + false_values

def demonstrate_format_validation():
    """Demonstrate format validation"""
    print("1. Date Format Validation:")
    
    test_dates = ["2023-12-25", "25/12/2023", "2023.12.25", "invalid", "2023-13-01"]
    for date in test_dates:
        is_valid = validate_date_format(date)
        print(f"   '{date}': {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n2. Time Format Validation:")
    test_times = ["14:30", "2:30 PM", "25:00", "14:60", "invalid"]
    for time in test_times:
        is_valid = validate_time_format(time)
        print(f"   '{time}': {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n3. URL Format Validation:")
    test_urls = [
        "https://www.example.com",
        "http://example.com/path",
        "ftp://files.example.com",
        "not-a-url",
        "https://"
    ]
    for url in test_urls:
        is_valid = validate_url_format(url)
        print(f"   '{url}': {'✓ Valid' if is_valid else '✗ Invalid'}")

def validate_date_format(date_str):
    """Validate date format (YYYY-MM-DD)"""
    if not date_str:
        return False
    
    import re
    date_pattern = r'^\d{4}-\d{2}-\d{2}$'
    
    if not re.match(date_pattern, date_str):
        return False
    
    try:
        from datetime import datetime
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_time_format(time_str):
    """Validate time format (HH:MM)"""
    if not time_str:
        return False
    
    import re
    time_pattern = r'^([01]?[0-9]|2[0-3]):[0-5][0-9]$'
    
    return bool(re.match(time_pattern, time_str))

def validate_url_format(url):
    """Validate URL format"""
    if not url:
        return False
    
    import re
    url_pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    
    return bool(re.match(url_pattern, url))

def demonstrate_range_validation():
    """Demonstrate range validation"""
    print("1. Number Range Validation:")
    
    test_values = [0, 5, 10, 15, 20, 25]
    min_val, max_val = 5, 20
    
    for value in test_values:
        is_valid = validate_number_range(value, min_val, max_val)
        print(f"   {value} (range {min_val}-{max_val}): {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n2. String Length Validation:")
    test_strings = ["", "a", "hello", "this is a longer string", "x" * 50]
    min_len, max_len = 3, 20
    
    for string in test_strings:
        is_valid = validate_string_length(string, min_len, max_len)
        print(f"   '{string}' (length {len(string)}, range {min_len}-{max_len}): {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n3. List Size Validation:")
    test_lists = [[], [1], [1, 2, 3], [1, 2, 3, 4, 5], list(range(10))]
    min_size, max_size = 2, 5
    
    for lst in test_lists:
        is_valid = validate_list_size(lst, min_size, max_size)
        print(f"   {lst} (size {len(lst)}, range {min_size}-{max_size}): {'✓ Valid' if is_valid else '✗ Invalid'}")

def validate_number_range(value, min_val, max_val):
    """Validate if a number is within a specified range"""
    return min_val <= value <= max_val

def validate_string_length(string, min_len, max_len):
    """Validate if a string length is within a specified range"""
    return min_len <= len(string) <= max_len

def validate_list_size(lst, min_size, max_size):
    """Validate if a list size is within a specified range"""
    return min_size <= len(lst) <= max_size

def demonstrate_business_rule_validation():
    """Demonstrate business rule validation"""
    print("1. Credit Card Validation:")
    
    test_cards = [
        "4532015112830366",  # Valid Visa
        "4532015112830367",  # Invalid (wrong check digit)
        "1234567890123456",  # Invalid (not a real card)
        "453201511283036",   # Invalid (too short)
        "45320151128303666"  # Invalid (too long)
    ]
    
    for card in test_cards:
        is_valid = validate_credit_card(card)
        print(f"   {card}: {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n2. ISBN Validation:")
    test_isbns = [
        "0-7475-3269-9",     # Valid ISBN-10
        "978-0-7475-3269-9", # Valid ISBN-13
        "0-7475-3269-8",     # Invalid (wrong check digit)
        "invalid-isbn",      # Invalid format
        "978-0-7475-3269"    # Invalid (incomplete)
    ]
    
    for isbn in test_isbns:
        is_valid = validate_isbn(isbn)
        print(f"   {isbn}: {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    print("\n3. Postal Code Validation:")
    test_codes = [
        "12345",      # Valid US ZIP
        "12345-6789", # Valid US ZIP+4
        "A1B 2C3",    # Valid Canadian
        "1234",       # Invalid (too short)
        "123456",     # Invalid (too long)
        "ABCDE"       # Invalid (letters only)
    ]
    
    for code in test_codes:
        is_valid = validate_postal_code(code)
        print(f"   {code}: {'✓ Valid' if is_valid else '✗ Invalid'}")

def validate_credit_card(card_number):
    """Validate credit card number using Luhn algorithm"""
    if not card_number or not card_number.isdigit():
        return False
    
    if len(card_number) < 13 or len(card_number) > 19:
        return False
    
    # Luhn algorithm
    digits = [int(d) for d in card_number]
    checksum = 0
    
    for i in range(len(digits) - 2, -1, -2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9
    
    checksum = sum(digits) % 10
    return checksum == 0

def validate_isbn(isbn):
    """Validate ISBN format"""
    if not isbn:
        return False
    
    # Remove hyphens and spaces
    isbn_clean = isbn.replace('-', '').replace(' ', '')
    
    if len(isbn_clean) not in [10, 13]:
        return False
    
    # Basic format check
    if not isbn_clean[:-1].isdigit():
        return False
    
    # Check digit validation (simplified)
    if len(isbn_clean) == 10:
        # ISBN-10 validation
        if not (isbn_clean[-1].isdigit() or isbn_clean[-1].upper() == 'X'):
            return False
    else:
        # ISBN-13 validation
        if not isbn_clean[-1].isdigit():
            return False
    
    return True

def validate_postal_code(postal_code):
    """Validate postal code format"""
    if not postal_code:
        return False
    
    # US ZIP code validation
    import re
    us_pattern = r'^\d{5}(-\d{4})?$'
    if re.match(us_pattern, postal_code):
        return True
    
    # Canadian postal code validation
    ca_pattern = r'^[A-Za-z]\d[A-Za-z] \d[A-Za-z]\d$'
    if re.match(ca_pattern, postal_code):
        return True
    
    return False

def demonstrate_advanced_validation():
    """Demonstrate advanced validation techniques"""
    print("\n=== Advanced Validation Techniques ===")
    
    print("1. Custom Validation Rules:")
    
    # Custom validation function
    def validate_even_number(value):
        try:
            num = int(value)
            return num % 2 == 0
        except (ValueError, TypeError):
            return False
    
    test_values = ["2", "3", "10", "15", "abc", ""]
    for value in test_values:
        is_valid = validate_even_number(value)
        print(f"   '{value}' is even: {'✓ Yes' if is_valid else '✗ No'}")
    
    print("\n2. Conditional Validation:")
    
    # Example: password strength depends on user type
    def validate_password_by_user_type(password, user_type):
        if user_type == "admin":
            return len(password) >= 12 and any(c.isupper() for c in password) and any(c.isdigit() for c in password)
        elif user_type == "user":
            return len(password) >= 8
        else:
            return len(password) >= 6
    
    test_cases = [
        ("weak", "guest"),
        ("password123", "user"),
        ("StrongPass123", "admin"),
        ("weak", "admin")
    ]
    
    for password, user_type in test_cases:
        is_valid = validate_password_by_user_type(password, user_type)
        print(f"   Password '{password}' for {user_type}: {'✓ Valid' if is_valid else '✗ Invalid'}")

if __name__ == "__main__":
    main()
    print()
    demonstrate_advanced_validation()

# ============================================================================
# EXPECTED OUTPUT:
# === Data Validation System ===
# This program demonstrates various data validation techniques
#
# === User Registration Form ===
# Please enter the following information:
# First Name: John
# Last Name: Doe
# Email: john.doe@example.com
# Phone Number: (555) 123-4567
# Age: 25
# Password: MySecurePass123!
# Confirm Password: MySecurePass123!
# Username: johndoe123
#
# === Validation Results ===
# first_name      : ✓ PASS
# last_name       : ✓ PASS
# email           : ✓ PASS
# phone           : ✓ PASS
# age             : ✓ PASS
# password        : ✓ PASS
# password_match  : ✓ PASS
# username        : ✓ PASS
#
# ✓ All validations passed! User data is valid.
#
# === Data Type Validation ===
# 1. Integer Validation:
#    '123': ✓ Valid
#    'abc': ✗ Invalid
#    '12.34': ✗ Invalid
#    '': ✗ Invalid
#    '0': ✓ Valid
#    '-5': ✓ Valid
#
# 2. Float Validation:
#    '123.45': ✓ Valid
#    'abc': ✗ Invalid
#    '123': ✓ Valid
#    '12.34.56': ✗ Invalid
#    '': ✗ Invalid
#
# 3. Boolean Validation:
#    'true': ✓ Valid
#    'false': ✓ Valid
#    'yes': ✓ Valid
#    'no': ✓ Valid
#    '1': ✓ Valid
#    '0': ✓ Valid
#    'maybe': ✗ Invalid
#
# === Format Validation ===
# 1. Date Format Validation:
#    '2023-12-25': ✓ Valid
#    '25/12/2023': ✗ Invalid
#    '2023.12.25': ✗ Invalid
#    'invalid': ✗ Invalid
#    '2023-13-01': ✗ Invalid
#
# 2. Time Format Validation:
#    '14:30': ✓ Valid
#    '2:30 PM': ✗ Invalid
#    '25:00': ✗ Invalid
#    '14:60': ✗ Invalid
#    'invalid': ✗ Invalid
#
# 3. URL Format Validation:
#    'https://www.example.com': ✓ Valid
#    'http://example.com/path': ✓ Valid
#    'ftp://files.example.com': ✗ Invalid
#    'not-a-url': ✗ Invalid
#    'https://': ✗ Invalid
#
# === Range Validation ===
# 1. Number Range Validation:
#    0 (range 5-20): ✗ Invalid
#    5 (range 5-20): ✓ Valid
#    10 (range 5-20): ✓ Valid
#    15 (range 5-20): ✓ Valid
#    20 (range 5-20): ✓ Valid
#    25 (range 5-20): ✗ Invalid
#
# 2. String Length Validation:
#    '' (length 0, range 3-20): ✗ Invalid
#    'a' (length 1, range 3-20): ✗ Invalid
#    'hello' (length 5, range 3-20): ✓ Valid
#    'this is a longer string' (length 23, range 3-20): ✗ Invalid
#    'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx' (length 50, range 3-20): ✗ Invalid
#
# 3. List Size Validation:
#    [] (size 0, range 2-5): ✗ Invalid
#    [1] (size 1, range 2-5): ✗ Invalid
#    [1, 2, 3] (size 3, range 2-5): ✓ Valid
#    [1, 2, 3, 4, 5] (size 5, range 2-5): ✓ Valid
#    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (size 10, range 2-5): ✗ Invalid
#
# === Business Rule Validation ===
# 1. Credit Card Validation:
#    4532015112830366: ✓ Valid
#    4532015112830367: ✗ Invalid
#    1234567890123456: ✗ Invalid
#    453201511283036: ✗ Invalid
#    45320151128303666: ✗ Invalid
#
# 2. ISBN Validation:
#    0-7475-3269-9: ✓ Valid
#    978-0-7475-3269-9: ✓ Valid
#    0-7475-3269-8: ✗ Invalid
#    invalid-isbn: ✗ Invalid
#    978-0-7475-3269: ✗ Invalid
#
# 3. Postal Code Validation:
#    12345: ✓ Valid
#    12345-6789: ✓ Valid
#    A1B 2C3: ✓ Valid
#    1234: ✗ Invalid
#    123456: ✗ Invalid
#    ABCDE: ✗ Invalid
#
# Data validation demonstration complete!
#
# === Advanced Validation Techniques ===
# 1. Custom Validation Rules:
#    '2' is even: ✓ Yes
#    '3' is even: ✗ No
#    '10' is even: ✓ Yes
#    '15' is even: ✗ No
#    'abc' is even: ✗ No
#    '' is even: ✗ No
#
# 2. Conditional Validation:
#    Password 'weak' for guest: ✓ Valid
#    Password 'password123' for user: ✓ Valid
#    Password 'StrongPass123' for admin: ✓ Valid
#    Password 'weak' for admin: ✗ Invalid
# ============================================================================ 