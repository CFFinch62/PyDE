import time

# FUNCITON DEFINITIONS
def sum_of_two_multiples(m1, m2, limit):
    sm = 0
    for num in range(limit):
        if (num % m1 == 0 or num % m2 == 0):
            sm += num
    return sm

# GLOBALS
M1 = 3
M2 = 5
LIMIT = 1000

# MAIN PROGRAM LOOP
if __name__ == "__main__":

    begin = time.time()

    print("PROJECT EULER PROBLEM 1")
    print("Find sum of all multiples of", M1, "or", M2, "below", LIMIT, ".")
    print()
    print("Sum is: ", sum_of_two_multiples(M1, M2, LIMIT))

    end = time.time()

    print("Main Solution Approach: Nested For-If Loop")
    print("Prosessing time:", end-begin)

# Expected sum: 233168
# Average prosessing time: 0.0017s
