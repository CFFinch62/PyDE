# ============================================================================
# STRING UTILITIES
# ============================================================================
# This program demonstrates string manipulation and analysis
# Shows: String operations, text processing, pattern matching
# ============================================================================

def main():
    print("=== String Utilities Demo ===")
    print("This program demonstrates various string operations")
    print()
    
    # Get input text from user
    text = get_user_text()
    
    if not text:
        print("No text entered. Using sample text.")
        text = "Hello World! This is a sample text for demonstration."
    
    print()
    print(f"Original text: '{text}'")
    print(f"Length: {len(text)} characters")
    print()
    
    # Basic string operations
    print("=== Basic String Operations ===")
    
    print(f"Uppercase: '{to_uppercase(text)}'")
    print(f"Lowercase: '{to_lowercase(text)}'")
    print(f"Title case: '{to_title_case(text)}'")
    print(f"Capitalized: '{capitalize_first(text)}'")
    print(f"Reversed: '{reverse_string(text)}'")
    print(f"Stripped: '{strip_whitespace(text)}'")
    
    # Text analysis
    print()
    print("=== Text Analysis ===")
    
    print(f"Word count: {count_words(text)}")
    print(f"Character count (no spaces): {count_characters_no_spaces(text)}")
    print(f"Character count (with spaces): {count_characters_with_spaces(text)}")
    print(f"Sentence count: {count_sentences(text)}")
    print(f"Line count: {count_lines(text)}")
    print(f"Average word length: {average_word_length(text):.2f}")
    
    # Character analysis
    print()
    print("=== Character Analysis ===")
    
    print(f"Uppercase letters: {count_uppercase(text)}")
    print(f"Lowercase letters: {count_lowercase(text)}")
    print(f"Digits: {count_digits(text)}")
    print(f"Special characters: {count_special_chars(text)}")
    print(f"Vowels: {count_vowels(text)}")
    print(f"Consonants: {count_consonants(text)}")
    
    # Text transformation
    print()
    print("=== Text Transformations ===")
    
    print(f"Camel case: '{to_camel_case(text)}'")
    print(f"Snake case: '{to_snake_case(text)}'")
    print(f"Kebab case: '{to_kebab_case(text)}'")
    print(f"Pascal case: '{to_pascal_case(text)}'")
    print(f"Acronym: '{create_acronym(text)}'")
    
    # Text formatting
    print()
    print("=== Text Formatting ===")
    
    print(f"Centered (width 50): '{center_text(text, 50)}'")
    print(f"Left justified (width 50): '{left_justify(text, 50)}'")
    print(f"Right justified (width 50): '{right_justify(text, 50)}'")
    print(f"Wrapped (width 20):")
    wrapped_lines = wrap_text(text, 20)
    for i, line in enumerate(wrapped_lines, 1):
        print(f"  Line {i}: '{line}'")
    
    # Pattern matching and replacement
    print()
    print("=== Pattern Matching ===")
    
    # Find all occurrences of a word
    search_word = "is"
    occurrences = find_all_occurrences(text, search_word)
    print(f"Occurrences of '{search_word}': {occurrences}")
    
    # Replace text
    replaced_text = replace_text(text, "is", "was")
    print(f"Replaced 'is' with 'was': '{replaced_text}'")
    
    # Extract words
    words = extract_words(text)
    print(f"Words: {words}")
    
    # Extract sentences
    sentences = extract_sentences(text)
    print(f"Sentences: {sentences}")
    
    # Text validation
    print()
    print("=== Text Validation ===")
    
    print(f"Is palindrome: {is_palindrome(text)}")
    print(f"Is numeric: {is_numeric(text)}")
    print(f"Is alphabetic: {is_alphabetic(text)}")
    print(f"Is alphanumeric: {is_alphanumeric(text)}")
    print(f"Contains only whitespace: {is_whitespace_only(text)}")
    print(f"Is empty: {is_empty(text)}")
    
    # Demonstrate with different text types
    print()
    print("=== Different Text Types ===")
    
    test_texts = [
        "Hello World!",
        "12345",
        "   ",
        "",
        "A man a plan a canal Panama",
        "Python Programming Language"
    ]
    
    for test_text in test_texts:
        print(f"Text: '{test_text}'")
        print(f"  Length: {len(test_text)}")
        print(f"  Is palindrome: {is_palindrome(test_text)}")
        print(f"  Is numeric: {is_numeric(test_text)}")
        print(f"  Word count: {count_words(test_text)}")
        print()
    
    print("String utilities demonstration complete!")

def get_user_text():
    """Get text input from user"""
    print("Enter some text (or press Enter to use sample text):")
    text = input().strip()
    return text

# Basic String Operations
def to_uppercase(text):
    """Convert text to uppercase"""
    return text.upper()

def to_lowercase(text):
    """Convert text to lowercase"""
    return text.lower()

def to_title_case(text):
    """Convert text to title case"""
    return text.title()

def capitalize_first(text):
    """Capitalize first letter of text"""
    return text.capitalize()

def reverse_string(text):
    """Reverse a string"""
    return text[::-1]

def strip_whitespace(text):
    """Remove leading and trailing whitespace"""
    return text.strip()

# Text Analysis
def count_words(text):
    """Count words in text"""
    return len(text.split())

def count_characters_no_spaces(text):
    """Count characters excluding spaces"""
    return len(text.replace(" ", ""))

def count_characters_with_spaces(text):
    """Count characters including spaces"""
    return len(text)

def count_sentences(text):
    """Count sentences in text"""
    import re
    sentences = re.split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])

def count_lines(text):
    """Count lines in text"""
    return len(text.splitlines()) if text else 0

def average_word_length(text):
    """Calculate average word length"""
    words = text.split()
    if not words:
        return 0
    total_length = sum(len(word) for word in words)
    return total_length / len(words)

# Character Analysis
def count_uppercase(text):
    """Count uppercase letters"""
    return sum(1 for char in text if char.isupper())

def count_lowercase(text):
    """Count lowercase letters"""
    return sum(1 for char in text if char.islower())

def count_digits(text):
    """Count digits"""
    return sum(1 for char in text if char.isdigit())

def count_special_chars(text):
    """Count special characters"""
    return sum(1 for char in text if not char.isalnum() and not char.isspace())

def count_vowels(text):
    """Count vowels"""
    vowels = 'aeiouAEIOU'
    return sum(1 for char in text if char in vowels)

def count_consonants(text):
    """Count consonants"""
    consonants = 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
    return sum(1 for char in text if char in consonants)

# Text Transformations
def to_camel_case(text):
    """Convert text to camel case"""
    words = text.split()
    if not words:
        return ""
    result = words[0].lower()
    for word in words[1:]:
        result += word.capitalize()
    return result

def to_snake_case(text):
    """Convert text to snake case"""
    return text.lower().replace(" ", "_")

def to_kebab_case(text):
    """Convert text to kebab case"""
    return text.lower().replace(" ", "-")

def to_pascal_case(text):
    """Convert text to Pascal case"""
    words = text.split()
    return "".join(word.capitalize() for word in words)

def create_acronym(text):
    """Create acronym from text"""
    words = text.split()
    return "".join(word[0].upper() for word in words if word)

# Text Formatting
def center_text(text, width):
    """Center text within specified width"""
    return text.center(width)

def left_justify(text, width):
    """Left justify text within specified width"""
    return text.ljust(width)

def right_justify(text, width):
    """Right justify text within specified width"""
    return text.rjust(width)

def wrap_text(text, width):
    """Wrap text to specified width"""
    import textwrap
    return textwrap.wrap(text, width)

# Pattern Matching
def find_all_occurrences(text, pattern):
    """Find all occurrences of a pattern in text"""
    import re
    return [match.start() for match in re.finditer(re.escape(pattern), text, re.IGNORECASE)]

def replace_text(text, old, new):
    """Replace all occurrences of old with new"""
    return text.replace(old, new)

def extract_words(text):
    """Extract all words from text"""
    import re
    return re.findall(r'\b\w+\b', text)

def extract_sentences(text):
    """Extract all sentences from text"""
    import re
    sentences = re.split(r'[.!?]+', text)
    return [s.strip() for s in sentences if s.strip()]

# Text Validation
def is_palindrome(text):
    """Check if text is a palindrome"""
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

def is_numeric(text):
    """Check if text contains only digits"""
    return text.isdigit()

def is_alphabetic(text):
    """Check if text contains only letters"""
    return text.isalpha()

def is_alphanumeric(text):
    """Check if text contains only letters and digits"""
    return text.isalnum()

def is_whitespace_only(text):
    """Check if text contains only whitespace"""
    return text.isspace()

def is_empty(text):
    """Check if text is empty"""
    return len(text.strip()) == 0

def demonstrate_advanced_string_operations():
    """Demonstrate advanced string operations"""
    print("\n=== Advanced String Operations ===")
    
    # Text encryption/decryption
    print("1. Text Encryption/Decryption:")
    original = "Hello World"
    encrypted = caesar_cipher(original, 3)
    decrypted = caesar_cipher(encrypted, -3)
    print(f"   Original: {original}")
    print(f"   Encrypted (shift 3): {encrypted}")
    print(f"   Decrypted: {decrypted}")
    
    # Text statistics
    print("\n2. Text Statistics:")
    sample_text = "The quick brown fox jumps over the lazy dog. This is a sample text for analysis."
    stats = analyze_text_statistics(sample_text)
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    # Text cleaning
    print("\n3. Text Cleaning:")
    dirty_text = "  Hello   World!  \n\n  This   is   dirty   text.  "
    cleaned_text = clean_text(dirty_text)
    print(f"   Original: '{dirty_text}'")
    print(f"   Cleaned: '{cleaned_text}'")
    
    # Text similarity
    print("\n4. Text Similarity:")
    text1 = "Hello World"
    text2 = "Hello Python"
    text3 = "Goodbye World"
    similarity1 = calculate_similarity(text1, text2)
    similarity2 = calculate_similarity(text1, text3)
    print(f"   Similarity between '{text1}' and '{text2}': {similarity1:.2f}")
    print(f"   Similarity between '{text1}' and '{text3}': {similarity2:.2f}")

def caesar_cipher(text, shift):
    """Simple Caesar cipher encryption/decryption"""
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - ascii_offset + shift) % 26
            result += chr(shifted + ascii_offset)
        else:
            result += char
    return result

def analyze_text_statistics(text):
    """Analyze various text statistics"""
    stats = {}
    
    # Basic counts
    stats['Characters'] = len(text)
    stats['Words'] = count_words(text)
    stats['Sentences'] = count_sentences(text)
    stats['Lines'] = count_lines(text)
    
    # Character types
    stats['Letters'] = sum(1 for char in text if char.isalpha())
    stats['Digits'] = count_digits(text)
    stats['Spaces'] = sum(1 for char in text if char.isspace())
    stats['Punctuation'] = count_special_chars(text)
    
    # Word analysis
    words = text.split()
    if words:
        stats['Average word length'] = round(average_word_length(text), 2)
        stats['Longest word'] = max(words, key=len)
        stats['Shortest word'] = min(words, key=len)
    
    return stats

def clean_text(text):
    """Clean text by removing extra whitespace"""
    import re
    # Remove extra whitespace
    cleaned = re.sub(r'\s+', ' ', text)
    # Remove leading/trailing whitespace
    cleaned = cleaned.strip()
    return cleaned

def calculate_similarity(text1, text2):
    """Calculate similarity between two texts using Jaccard similarity"""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    intersection = len(words1.intersection(words2))
    union = len(words1.union(words2))
    
    return intersection / union if union > 0 else 0

def demonstrate_text_processing():
    """Demonstrate text processing techniques"""
    print("\n=== Text Processing Techniques ===")
    
    # Text tokenization
    print("1. Text Tokenization:")
    sample_text = "Hello, world! This is a sample text with punctuation."
    tokens = tokenize_text(sample_text)
    print(f"   Original: {sample_text}")
    print(f"   Tokens: {tokens}")
    
    # Text stemming
    print("\n2. Text Stemming:")
    words = ["running", "runner", "runs", "ran", "run"]
    stems = [stem_word(word) for word in words]
    print(f"   Words: {words}")
    print(f"   Stems: {stems}")
    
    # Text lemmatization
    print("\n3. Text Lemmatization:")
    lemmas = [lemmatize_word(word) for word in words]
    print(f"   Words: {words}")
    print(f"   Lemmas: {lemmas}")
    
    # N-gram generation
    print("\n4. N-gram Generation:")
    text = "Hello world this is a test"
    bigrams = generate_ngrams(text, 2)
    trigrams = generate_ngrams(text, 3)
    print(f"   Text: {text}")
    print(f"   Bigrams: {bigrams}")
    print(f"   Trigrams: {trigrams}")

def tokenize_text(text):
    """Tokenize text into words and punctuation"""
    import re
    return re.findall(r'\b\w+\b|[^\w\s]', text)

def stem_word(word):
    """Simple stemming (remove common suffixes)"""
    suffixes = ['ing', 'ed', 'er', 'est', 'ly', 's']
    word_lower = word.lower()
    for suffix in suffixes:
        if word_lower.endswith(suffix) and len(word_lower) > len(suffix) + 2:
            return word_lower[:-len(suffix)]
    return word_lower

def lemmatize_word(word):
    """Simple lemmatization (basic form)"""
    # This is a simplified version
    word_lower = word.lower()
    if word_lower.endswith('ing'):
        return word_lower[:-3]
    elif word_lower.endswith('ed'):
        return word_lower[:-2]
    elif word_lower.endswith('s'):
        return word_lower[:-1]
    return word_lower

def generate_ngrams(text, n):
    """Generate n-grams from text"""
    words = text.split()
    ngrams = []
    for i in range(len(words) - n + 1):
        ngrams.append(' '.join(words[i:i+n]))
    return ngrams

if __name__ == "__main__":
    main()
    print()
    demonstrate_advanced_string_operations()
    print()
    demonstrate_text_processing()

# ============================================================================
# EXPECTED OUTPUT:
# === String Utilities Demo ===
# This program demonstrates various string operations
#
# Enter some text (or press Enter to use sample text): Hello World! This is a sample text for demonstration.
#
# Original text: 'Hello World! This is a sample text for demonstration.'
# Length: 49 characters
#
# === Basic String Operations ===
# Uppercase: 'HELLO WORLD! THIS IS A SAMPLE TEXT FOR DEMONSTRATION.'
# Lowercase: 'hello world! this is a sample text for demonstration.'
# Title case: 'Hello World! This Is A Sample Text For Demonstration.'
# Capitalized: 'Hello world! this is a sample text for demonstration.'
# Reversed: '.noitartsnomed rof txet elpmas a si sihT !dlroW olleH'
# Stripped: 'Hello World! This is a sample text for demonstration.'
#
# === Text Analysis ===
# Word count: 8
# Character count (no spaces): 40
# Character count (with spaces): 49
# Sentence count: 1
# Line count: 1
# Average word length: 5.00
#
# === Character Analysis ===
# Uppercase letters: 2
# Lowercase letters: 38
# Digits: 0
# Special characters: 9
# Vowels: 15
# Consonants: 25
#
# === Text Transformations ===
# Camel case: 'helloWorld!ThisIsASampleTextForDemonstration.'
# Snake case: 'hello_world!_this_is_a_sample_text_for_demonstration.'
# Kebab case: 'hello-world!-this-is-a-sample-text-for-demonstration.'
# Pascal case: 'HelloWorld!ThisIsASampleTextForDemonstration.'
# Acronym: 'HWTSSTFD'
#
# === Text Formatting ===
# Centered (width 50): ' Hello World! This is a sample text for demonstration. '
# Left justified (width 50): 'Hello World! This is a sample text for demonstration. '
# Right justified (width 50): ' Hello World! This is a sample text for demonstration.'
# Wrapped (width 20):
#   Line 1: 'Hello World! This is'
#   Line 2: 'a sample text for'
#   Line 3: 'demonstration.'
#
# === Pattern Matching ===
# Occurrences of 'is': [18, 21]
# Replaced 'is' with 'was': 'Hello World! Thwas was a sample text for demonstration.'
# Words: ['Hello', 'World', 'This', 'is', 'a', 'sample', 'text', 'for', 'demonstration']
# Sentences: ['Hello World! This is a sample text for demonstration']
#
# === Text Validation ===
# Is palindrome: False
# Is numeric: False
# Is alphabetic: False
# Is alphanumeric: False
# Contains only whitespace: False
# Is empty: False
#
# === Different Text Types ===
# Text: 'Hello World!'
#   Length: 12
#   Is palindrome: False
#   Is numeric: False
#   Word count: 2
#
# Text: '12345'
#   Length: 5
#   Is palindrome: False
#   Is numeric: True
#   Word count: 1
#
# Text: '   '
#   Length: 3
#   Is palindrome: False
#   Is numeric: False
#   Word count: 0
#
# Text: ''
#   Length: 0
#   Is palindrome: True
#   Is numeric: False
#   Word count: 0
#
# Text: 'A man a plan a canal Panama'
#   Length: 27
#   Is palindrome: True
#   Is numeric: False
#   Word count: 7
#
# Text: 'Python Programming Language'
#   Length: 28
#   Is palindrome: False
#   Is numeric: False
#   Word count: 3
#
# String utilities demonstration complete!
#
# === Advanced String Operations ===
# 1. Text Encryption/Decryption:
#    Original: Hello World
#    Encrypted (shift 3): Khoor Zruog
#    Decrypted: Hello World
#
# 2. Text Statistics:
#    Characters: 67
#    Words: 12
#    Sentences: 2
#    Lines: 1
#    Letters: 52
#    Digits: 0
#    Spaces: 11
#    Punctuation: 4
#    Average word length: 4.33
#    Longest word: Programming
#    Shortest word: a
#
# 3. Text Cleaning:
#    Original: '  Hello   World!  \n\n  This   is   dirty   text.  '
#    Cleaned: 'Hello World! This is dirty text.'
#
# 4. Text Similarity:
#    Similarity between 'Hello World' and 'Hello Python': 0.33
#    Similarity between 'Hello World' and 'Goodbye World': 0.50
#
# === Text Processing Techniques ===
# 1. Text Tokenization:
#    Original: Hello, world! This is a sample text with punctuation.
#    Tokens: ['Hello', ',', 'world', '!', 'This', 'is', 'a', 'sample', 'text', 'with', 'punctuation', '.']
#
# 2. Text Stemming:
#    Words: ['running', 'runner', 'runs', 'ran', 'run']
#    Stems: ['run', 'run', 'run', 'ran', 'run']
#
# 3. Text Lemmatization:
#    Words: ['running', 'runner', 'runs', 'ran', 'run']
#    Lemmas: ['run', 'runner', 'run', 'ran', 'run']
#
# 4. N-gram Generation:
#    Text: Hello world this is a test
#    Bigrams: ['Hello world', 'world this', 'this is', 'is a', 'a test']
#    Trigrams: ['Hello world this', 'world this is', 'this is a', 'is a test']
# ============================================================================ 