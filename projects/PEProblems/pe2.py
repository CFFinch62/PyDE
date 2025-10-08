import time


# FUNCITON DEFINITIONS
def fib_even_sum(limit):
    fsum = 0
    first = 1
    second = 2
    even_total = 2
    while fsum < limit:
        fsum = first + second
        if (fsum % 2) == 0:
            even_total += fsum
        first = second
        second = fsum
    return even_total


# MAIN PROGRAM LOOP
if __name__ == "__main__":

    begin = time.time()

    print("PROJECT EULER PROBLEM 2:")
    print("Find the sum of all even terms in a Fibonacci")
    print("series whose value does not exceed 4000000.")
    print()
    print("Sum of all even terms is:", fib_even_sum(4000000))
    print()
    end = time.time()

    print("Main Solution Approach: While Loop")
    print("Prosessing time:", end - begin)

# Expected sum: 4613732
# Avgerage prosessing time: 0.0016s
