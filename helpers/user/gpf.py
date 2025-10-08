def greatest_prime_factor(n):
    """
    Find the greatest prime factor of a number efficiently.
    
    Args:
        n (int): The number to find the greatest prime factor of
        
    Returns:
        int: The greatest prime factor of n
        
    Example:
        >>> greatest_prime_factor(13195)
        29
    """
    # Handle edge cases
    if n < 2:
        return n
    
    # Remove all factors of 2
    while n % 2 == 0:
        n //= 2
    if n == 1:
        return 2
    
    # Check odd numbers up to sqrt(n)
    i = 3
    while i * i <= n:
        while n % i == 0:
            n //= i
        i += 2
    
    # If n is still greater than 2, it's prime
    return n if n > 2 else i - 2