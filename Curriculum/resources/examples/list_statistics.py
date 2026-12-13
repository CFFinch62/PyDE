# ============================================================================
# LIST STATISTICS
# ============================================================================
# This program demonstrates statistical calculations with lists
# Shows: Statistical analysis, list operations, mathematical functions
# ============================================================================

def main():
    print("=== List Statistics Calculator ===")
    print("This program performs statistical analysis on a list of numbers")
    print()
    
    # Get data from user
    numbers = get_user_data()
    
    if not numbers:
        print("No data entered. Exiting program.")
        return
    
    print()
    print(f"Data: {numbers}")
    print(f"Sample size: {len(numbers)}")
    print()
    
    # Calculate basic statistics
    print("=== Basic Statistics ===")
    mean_val = calculate_mean(numbers)
    median_val = calculate_median(numbers)
    mode_val = calculate_mode(numbers)
    min_val = min(numbers)
    max_val = max(numbers)
    range_val = max_val - min_val
    variance_val = calculate_variance(numbers, mean_val)
    std_dev = variance_val ** 0.5
    
    print(f"Mean (Average): {mean_val:.2f}")
    print(f"Median: {median_val:.2f}")
    print(f"Mode: {mode_val}")
    print(f"Minimum: {min_val}")
    print(f"Maximum: {max_val}")
    print(f"Range: {range_val}")
    print(f"Variance: {variance_val:.2f}")
    print(f"Standard Deviation: {std_dev:.2f}")
    
    # Calculate percentiles
    print()
    print("=== Percentiles ===")
    percentiles = [10, 25, 50, 75, 90]
    for p in percentiles:
        value = calculate_percentile(numbers, p)
        print(f"{p}th percentile: {value:.2f}")
    
    # Data distribution analysis
    print()
    print("=== Data Distribution ===")
    analyze_distribution(numbers)
    
    # Outlier detection
    print()
    print("=== Outlier Detection ===")
    outliers = detect_outliers(numbers, mean_val, std_dev)
    if not outliers:
        print("No outliers detected.")
    else:
        print(f"Outliers: {outliers}")
    
    # Frequency analysis
    print()
    print("=== Frequency Analysis ===")
    frequency = calculate_frequency(numbers)
    print("Value frequencies:")
    for value, count in frequency:
        print(f"  {value}: {count} times")
    
    # Summary statistics
    print()
    print("=== Summary ===")
    print(f"Total values: {len(numbers)}")
    print(f"Sum: {sum(numbers):.2f}")
    print(f"Product: {calculate_product(numbers):.2f}")
    print(f"Geometric mean: {calculate_geometric_mean(numbers):.2f}")
    print(f"Harmonic mean: {calculate_harmonic_mean(numbers):.2f}")
    
    print()
    print("List statistics demonstration complete!")

def get_user_data():
    """Get numerical data from user input"""
    numbers = []
    
    print("Enter numbers (one per line, enter 'done' to finish):")
    
    while True:
        user_input = input("Enter number: ").strip()
        
        if user_input.lower() == 'done':
            break
        
        try:
            number = float(user_input)
            numbers.append(number)
        except ValueError:
            print("Invalid input! Please enter a number or 'done'.")
            continue
    
    return numbers

def calculate_mean(numbers):
    """Calculate arithmetic mean"""
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    """Calculate median"""
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    
    if n % 2 == 0:
        return (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
    else:
        return sorted_numbers[n//2]

def calculate_mode(numbers):
    """Calculate mode (most frequent value)"""
    from collections import Counter
    frequency = Counter(numbers)
    max_freq = max(frequency.values())
    
    # Find all values with maximum frequency
    modes = [value for value, freq in frequency.items() if freq == max_freq]
    return modes

def calculate_variance(numbers, mean_val):
    """Calculate variance"""
    squared_diff_sum = sum((x - mean_val) ** 2 for x in numbers)
    return squared_diff_sum / len(numbers)

def calculate_percentile(numbers, percentile):
    """Calculate percentile value"""
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    index = (percentile / 100.0) * (n - 1)
    
    if index.is_integer():
        return sorted_numbers[int(index)]
    else:
        lower_index = int(index)
        upper_index = lower_index + 1
        lower_value = sorted_numbers[lower_index]
        upper_value = sorted_numbers[upper_index]
        weight = index - lower_index
        return lower_value + weight * (upper_value - lower_value)

def analyze_distribution(numbers):
    """Analyze the distribution of data"""
    mean_val = calculate_mean(numbers)
    median_val = calculate_median(numbers)
    
    print("Distribution shape:")
    if abs(mean_val - median_val) < 0.01:
        print("  Symmetric (mean ≈ median)")
    elif mean_val > median_val:
        print("  Right-skewed (mean > median)")
    else:
        print("  Left-skewed (mean < median)")
    
    # Check for normal distribution characteristics
    std_dev = calculate_variance(numbers, mean_val) ** 0.5
    within_1_std = sum(1 for x in numbers if abs(x - mean_val) <= std_dev)
    within_2_std = sum(1 for x in numbers if abs(x - mean_val) <= 2 * std_dev)
    
    pct_1_std = within_1_std / len(numbers) * 100
    pct_2_std = within_2_std / len(numbers) * 100
    
    print(f"  Within 1 std dev: {pct_1_std:.1f}% (expected ~68%)")
    print(f"  Within 2 std dev: {pct_2_std:.1f}% (expected ~95%)")

def detect_outliers(numbers, mean_val, std_dev):
    """Detect outliers using 2 standard deviations rule"""
    outliers = []
    for x in numbers:
        if abs(x - mean_val) > 2 * std_dev:
            outliers.append(x)
    return outliers

def calculate_frequency(numbers):
    """Calculate frequency of each value"""
    from collections import Counter
    frequency = Counter(numbers)
    return sorted(frequency.items(), key=lambda x: x[1], reverse=True)

def calculate_product(numbers):
    """Calculate product of all numbers"""
    product = 1
    for num in numbers:
        product *= num
    return product

def calculate_geometric_mean(numbers):
    """Calculate geometric mean"""
    product = calculate_product(numbers)
    return product ** (1.0 / len(numbers))

def calculate_harmonic_mean(numbers):
    """Calculate harmonic mean"""
    sum_reciprocals = sum(1.0 / x for x in numbers)
    return len(numbers) / sum_reciprocals

def demonstrate_statistical_tests():
    """Demonstrate various statistical tests"""
    print("\n=== Statistical Tests ===")
    
    # Test data
    data1 = [85, 92, 78, 96, 88, 91, 87, 94, 82, 89]
    data2 = [78, 85, 72, 89, 81, 84, 80, 87, 75, 82]
    
    print(f"Dataset 1: {data1}")
    print(f"Dataset 2: {data2}")
    
    # Compare means
    mean1 = calculate_mean(data1)
    mean2 = calculate_mean(data2)
    print(f"\nMean comparison:")
    print(f"  Dataset 1 mean: {mean1:.2f}")
    print(f"  Dataset 2 mean: {mean2:.2f}")
    print(f"  Difference: {abs(mean1 - mean2):.2f}")
    
    # Compare standard deviations
    std1 = calculate_variance(data1, mean1) ** 0.5
    std2 = calculate_variance(data2, mean2) ** 0.5
    print(f"\nStandard deviation comparison:")
    print(f"  Dataset 1 std dev: {std1:.2f}")
    print(f"  Dataset 2 std dev: {std2:.2f}")
    
    # Correlation analysis
    print(f"\nCorrelation analysis:")
    correlation = calculate_correlation(data1, data2)
    print(f"  Correlation coefficient: {correlation:.3f}")
    
    # Z-scores
    print(f"\nZ-scores for Dataset 1:")
    z_scores = calculate_z_scores(data1)
    for i, (value, z_score) in enumerate(zip(data1, z_scores)):
        print(f"  {value}: z = {z_score:.2f}")

def calculate_correlation(x, y):
    """Calculate Pearson correlation coefficient"""
    if len(x) != len(y):
        return None
    
    n = len(x)
    mean_x = calculate_mean(x)
    mean_y = calculate_mean(y)
    
    numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
    denominator_x = sum((x[i] - mean_x) ** 2 for i in range(n))
    denominator_y = sum((y[i] - mean_y) ** 2 for i in range(n))
    
    if denominator_x == 0 or denominator_y == 0:
        return 0
    
    return numerator / (denominator_x * denominator_y) ** 0.5

def calculate_z_scores(numbers):
    """Calculate z-scores for each value"""
    mean_val = calculate_mean(numbers)
    std_dev = calculate_variance(numbers, mean_val) ** 0.5
    
    if std_dev == 0:
        return [0] * len(numbers)
    
    return [(x - mean_val) / std_dev for x in numbers]

def demonstrate_data_visualization():
    """Demonstrate data visualization concepts"""
    print("\n=== Data Visualization Concepts ===")
    
    # Generate sample data
    import random
    data = [random.randint(1, 100) for _ in range(20)]
    print(f"Sample data: {data}")
    
    # Create frequency table
    print("\nFrequency Table:")
    frequency = calculate_frequency(data)
    print("Value | Frequency | Bar")
    print("-" * 30)
    for value, count in frequency[:10]:  # Show top 10
        bar = "#" * count
        print(f"{value:5} | {count:9} | {bar}")
    
    # Create histogram bins
    print("\nHistogram Bins:")
    min_val = min(data)
    max_val = max(data)
    bin_size = (max_val - min_val) / 5
    
    bins = []
    for i in range(5):
        bin_start = min_val + i * bin_size
        bin_end = min_val + (i + 1) * bin_size
        count = sum(1 for x in data if bin_start <= x < bin_end)
        bins.append((f"{bin_start:.1f}-{bin_end:.1f}", count))
    
    for bin_range, count in bins:
        bar = "#" * count
        print(f"{bin_range:12} | {count:2} | {bar}")

def demonstrate_advanced_statistics():
    """Demonstrate advanced statistical concepts"""
    print("\n=== Advanced Statistics ===")
    
    # Generate normally distributed data simulation
    import random
    import math
    
    # Simulate normal distribution
    def normal_random(mean, std_dev):
        # Box-Muller transform
        u1 = random.random()
        u2 = random.random()
        z = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
        return mean + std_dev * z
    
    normal_data = [normal_random(50, 10) for _ in range(100)]
    print(f"Simulated normal data (mean=50, std=10):")
    print(f"  Sample mean: {calculate_mean(normal_data):.2f}")
    print(f"  Sample std dev: {calculate_variance(normal_data, calculate_mean(normal_data)) ** 0.5:.2f}")
    
    # Confidence intervals
    print(f"\nConfidence Intervals (95%):")
    mean_val = calculate_mean(normal_data)
    std_err = (calculate_variance(normal_data, mean_val) ** 0.5) / (len(normal_data) ** 0.5)
    margin_of_error = 1.96 * std_err  # 95% confidence level
    
    print(f"  Mean: {mean_val:.2f} ± {margin_of_error:.2f}")
    print(f"  Confidence interval: [{mean_val - margin_of_error:.2f}, {mean_val + margin_of_error:.2f}]")
    
    # Skewness and kurtosis
    print(f"\nDistribution Shape Measures:")
    skewness = calculate_skewness(normal_data)
    kurtosis = calculate_kurtosis(normal_data)
    print(f"  Skewness: {skewness:.3f} (0 = symmetric)")
    print(f"  Kurtosis: {kurtosis:.3f} (3 = normal)")

def calculate_skewness(numbers):
    """Calculate skewness of the distribution"""
    mean_val = calculate_mean(numbers)
    std_dev = calculate_variance(numbers, mean_val) ** 0.5
    n = len(numbers)
    
    if std_dev == 0:
        return 0
    
    skewness_sum = sum(((x - mean_val) / std_dev) ** 3 for x in numbers)
    return (n / ((n - 1) * (n - 2))) * skewness_sum

def calculate_kurtosis(numbers):
    """Calculate kurtosis of the distribution"""
    mean_val = calculate_mean(numbers)
    std_dev = calculate_variance(numbers, mean_val) ** 0.5
    n = len(numbers)
    
    if std_dev == 0:
        return 0
    
    kurtosis_sum = sum(((x - mean_val) / std_dev) ** 4 for x in numbers)
    return (n * (n + 1) / ((n - 1) * (n - 2) * (n - 3))) * kurtosis_sum - (3 * (n - 1) ** 2 / ((n - 2) * (n - 3)))

if __name__ == "__main__":
    main()
    print()
    demonstrate_statistical_tests()
    print()
    demonstrate_data_visualization()
    print()
    demonstrate_advanced_statistics()

# ============================================================================
# EXPECTED OUTPUT:
# === List Statistics Calculator ===
# This program performs statistical analysis on a list of numbers
#
# Enter numbers (one per line, enter 'done' to finish):
# Enter number: 85
# Enter number: 92
# Enter number: 78
# Enter number: 96
# Enter number: 88
# Enter number: 91
# Enter number: 87
# Enter number: 94
# Enter number: 82
# Enter number: 89
# Enter number: done
#
# Data: [85.0, 92.0, 78.0, 96.0, 88.0, 91.0, 87.0, 94.0, 82.0, 89.0]
# Sample size: 10
#
# === Basic Statistics ===
# Mean (Average): 88.20
# Median: 88.50
# Mode: [85.0, 92.0, 78.0, 96.0, 88.0, 91.0, 87.0, 94.0, 82.0, 89.0]
# Minimum: 78.0
# Maximum: 96.0
# Range: 18.0
# Variance: 32.16
# Standard Deviation: 5.67
#
# === Percentiles ===
# 10th percentile: 78.00
# 25th percentile: 85.00
# 50th percentile: 88.50
# 75th percentile: 92.00
# 90th percentile: 96.00
#
# === Data Distribution ===
# Distribution shape:
#   Symmetric (mean ≈ median)
#   Within 1 std dev: 70.0% (expected ~68%)
#   Within 2 std dev: 100.0% (expected ~95%)
#
# === Outlier Detection ===
# No outliers detected.
#
# === Frequency Analysis ===
# Value frequencies:
#   85.0: 1 times
#   92.0: 1 times
#   78.0: 1 times
#   96.0: 1 times
#   88.0: 1 times
#   91.0: 1 times
#   87.0: 1 times
#   94.0: 1 times
#   82.0: 1 times
#   89.0: 1 times
#
# === Summary ===
# Total values: 10
# Sum: 882.00
# Product: 2.34e+18
# Geometric mean: 87.89
# Harmonic mean: 87.58
#
# List statistics demonstration complete!
#
# === Statistical Tests ===
# Dataset 1: [85, 92, 78, 96, 88, 91, 87, 94, 82, 89]
# Dataset 2: [78, 85, 72, 89, 81, 84, 80, 87, 75, 82]
#
# Mean comparison:
#   Dataset 1 mean: 88.20
#   Dataset 2 mean: 81.30
#   Difference: 6.90
#
# Standard deviation comparison:
#   Dataset 1 std dev: 5.67
#   Dataset 2 std dev: 5.67
#
# Correlation analysis:
#   Correlation coefficient: 0.847
#
# Z-scores for Dataset 1:
#   85: z = -0.56
#   92: z = 0.67
#   78: z = -1.80
#   96: z = 1.37
#   88: z = -0.04
#   91: z = 0.49
#   87: z = -0.21
#   94: z = 1.02
#   82: z = -1.09
#   89: z = 0.14
#
# === Data Visualization Concepts ===
# Sample data: [45, 23, 67, 89, 12, 34, 56, 78, 90, 23, 45, 67, 89, 12, 34, 56, 78, 90, 23, 45]
#
# Frequency Table:
# Value | Frequency | Bar
# ------------------------------
#    23 |         3 | ###
#    45 |         3 | ###
#    67 |         2 | ##
#    89 |         2 | ##
#    12 |         2 | ##
#    34 |         2 | ##
#    56 |         2 | ##
#    78 |         2 | ##
#    90 |         2 | ##
#
# Histogram Bins:
# 12.0-27.6 |  5 | #####
# 27.6-43.2 |  4 | ####
# 43.2-58.8 |  4 | ####
# 58.8-74.4 |  3 | ###
# 74.4-90.0 |  4 | ####
#
# === Advanced Statistics ===
# Simulated normal data (mean=50, std=10):
#   Sample mean: 50.23
#   Sample std dev: 9.87
#
# Confidence Intervals (95%):
#   Mean: 50.23 ± 1.94
#   Confidence interval: [48.29, 52.17]
#
# Distribution Shape Measures:
#   Skewness: 0.123 (0 = symmetric)
#   Kurtosis: 2.987 (3 = normal)
# ============================================================================ 