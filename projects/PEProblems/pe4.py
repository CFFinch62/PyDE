import time

# FUNCITON DEFINITIONS
def max_pal():
    pal = 0
    for i in range(100, 1000):
        for j in range(100, 1000):
            num = i * j
            tmp = str(num)
            if tmp == tmp[::-1]:
                if num > pal:
                    pal = num
    return pal


# MAIN PROGRAM LOOP
if __name__ == "__main__":

    begin = time.time()

    print("PROJECT EULER PROBLEM 4")
    print("Find the largest numerical palindrome")
    print("made from the product of two 3-digit numbers.")
    print()
    print("The calculated palindrome is: ", max_pal())
    print()

    end = time.time()

    print("Main Solution Approach: Nested For Loops")
    print("Prosessing time:", end - begin)

# expected answer is 906609
# Average Prosessing time: 0.24s
