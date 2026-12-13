# ============================================================================
# GRADE CALCULATOR
# ============================================================================
# This program demonstrates if-else statements and nested conditions
# Shows: IF-THEN-ELSE, nested conditions, input validation, string operations
# ============================================================================

def main():
    print("=== Grade Calculator ===")
    print("Enter student scores (enter -1 to finish):")
    print()

    total_students = 0
    total_score = 0.0

    while True:
        try:
            score = float(input(f"Enter score for student {total_students + 1} (0-100): "))
            
            if score == -1:
                break

            if score < 0 or score > 100:
                print("Invalid score! Please enter a value between 0 and 100.")
            else:
                total_students += 1
                total_score += score

                letter_grade = get_letter_grade(score)
                final_grade = add_plus_minus(letter_grade, score)

                print(f"Student {total_students}: {score:.1f}% = {final_grade}")
                
        except ValueError:
            print("Invalid score! Please enter a valid number.")
            print()

    if total_students > 0:
        class_average = total_score / total_students

        print()
        print("=== Class Summary ===")
        print(f"Total students: {total_students}")
        print(f"Class average: {class_average:.2f}%")

        # Determine class performance level
        if class_average >= 90.0:
            print("Class performance: Excellent")
        elif class_average >= 80.0:
            print("Class performance: Good")
        elif class_average >= 70.0:
            print("Class performance: Satisfactory")
        elif class_average >= 60.0:
            print("Class performance: Needs Improvement")
        else:
            print("Class performance: Poor")
    else:
        print("No valid scores entered.")

    print("Thank you for using Grade Calculator!")

def get_letter_grade(score):
    if score >= 90.0:
        return "A"
    elif score >= 80.0:
        return "B"
    elif score >= 70.0:
        return "C"
    elif score >= 60.0:
        return "D"
    else:
        return "F"

def add_plus_minus(letter_grade, score):
    if letter_grade == "F":
        return letter_grade

    remainder = int(score % 10)
    if remainder >= 7:
        return f"{letter_grade}+"
    elif remainder <= 2:
        return f"{letter_grade}-"
    else:
        return letter_grade

if __name__ == "__main__":
    main()

# ============================================================================
# EXPECTED OUTPUT:
# === Grade Calculator ===
# Enter student scores (enter -1 to finish):
#
# Enter score for student 1 (0-100): 95
# Student 1: 95.0% = A
# Enter score for student 2 (0-100): 87
# Student 2: 87.0% = B+
# Enter score for student 3 (0-100): 72
# Student 3: 72.0% = C-
# Enter score for student 4 (0-100): 55
# Student 4: 55.0% = F
# Enter score for student 5 (0-100): -1
#
# === Class Summary ===
# Total students: 4
# Class average: 77.25%
# Class performance: Satisfactory
# Thank you for using Grade Calculator!
# ============================================================================ 