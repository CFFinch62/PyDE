import time


def greatest_prime_factor(n):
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


# MAIN PROGRAM LOOP
if __name__ == "__main__":

    begin = time.time()

    print("PROJECT EULER PROBLEM 3")
    print("What us the largest prime factor of 600851475143.")
    print()
    answer = greatest_prime_factor(600851475143)
    print("The greatest prime factor is: ", answer)
    print()

    end = time.time()

    print("Main Solution Approach: Nested For-If Loop")
    print("Prosessing time:", end - begin)

# expected answer 6857
# Average prosessing time: 0.8s
