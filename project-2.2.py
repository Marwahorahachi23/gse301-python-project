def validate_student_input():
    print("\n" + "=" * 60)
    print("STUDENT INFORMATION VALIDATION SYSTEM")
    print("=" * 60)

    while True:
        print("\nPlease enter student information:")
        print("(Type 'quit' at any time to exit)")

        age_input = input("\nEnter age (16-40): ")
        if age_input.lower() == 'quit':
            print("Exiting validation system...")
            break

        cgpa_input = input("Enter CGPA (0.0-5.0): ")
        if cgpa_input.lower() == 'quit':
            print("Exiting validation system...")
            break

        try:
            age = int(age_input)
            cgpa = float(cgpa_input)

            if age < 16 or age > 40:
                raise ValueError(f"Age {age} is not between 16 and 40")

            if cgpa < 0.0 or cgpa > 5.0:
                raise ValueError(f"CGPA {cgpa} is not between 0.0 and 5.0")

            print("\n" + "=" * 40)
            print("VALIDATION SUCCESSFUL!")
            print("=" * 40)
            print(f"Age: {age} years (Type: {type(age)})")
            print(f"CGPA: {cgpa:.2f} (Type: {type(cgpa)})")
            print("=" * 40)

            if cgpa >= 2.0:
                print("Status: Good academic standing ✓")
            else:
                print("Status: Academic probation - seek advisor")

            if age <= 20:
                age_group = "Young undergraduate"
            elif age <= 25:
                age_group = "Mid-level undergraduate"
            elif age <= 30:
                age_group = "Mature undergraduate"
            else:
                age_group = "Non-traditional student"

            print(f"Classification: {age_group}")

        except ValueError as e:
            if "invalid literal for int()" in str(e) or "invalid literal for float()" in str(e):
                print("\n❌ ERROR: Please enter valid numbers only")
                print("   Age must be an integer (e.g., 21)")
                print("   CGPA must be a decimal number (e.g., 3.75)")
            else:
                print(f"\n❌ ERROR: {e}")

            print("\nPlease try again with valid inputs.")

        except Exception as e:
            print(f"\n❌ UNEXPECTED ERROR: {e}")
            print("Please try again.")


def demonstrate_all_tasks():
    print("=" * 60)
    print("COMPLETE DEMONSTRATION OF TASK 2")
    print("=" * 60)

    print("\n1. DEMONSTRATING GRADING SYSTEM (Task 2.1)")
    print("-" * 40)

    test_scores = [95, 85, 75, 65, 55, 45, -5, 105]

    for score in test_scores:
        grade = calculate_grade(score)
        feedback = provide_feedback(grade)
        if 0 <= score <= 100:
            print(f"Score: {score:3d} -> Grade: {grade} -> {feedback}")
        else:
            print(f"Score: {score:3d} -> {grade}")

    print("\n2. INTERACTIVE GRADING SYSTEM")
    grade_and_feedback_system()

    print("\n3. INTERACTIVE VALIDATION SYSTEM (Task 2.2)")
    validate_student_input()

    print("\n" + "=" * 60)
    print("SAMPLE STUDENT DATA PROCESSING")
    print("=" * 60)

    sample_students = [
        {"name": "John", "age_str": "20", "cgpa_str": "3.75"},
        {"name": "Sarah", "age_str": "nineteen", "cgpa_str": "3.5"},
        {"name": "Mike", "age_str": "25", "cgpa_str": "6.0"},
        {"name": "Emma", "age_str": "15", "cgpa_str": "4.0"},
        {"name": "David", "age_str": "30", "cgpa_str": "2.5"}
    ]

    for student in sample_students:
        print(f"\nProcessing {student['name']}:")
        print(f"  Age input: '{student['age_str']}'")
        print(f"  CGPA input: '{student['cgpa_str']}'")

        try:
            age = int(student['age_str'])
            cgpa = float(student['cgpa_str'])

            if 16 <= age <= 40 and 0.0 <= cgpa <= 5.0:
                print(f"  ✓ Valid: Age={age}, CGPA={cgpa:.2f}")
            else:
                if age < 16 or age > 40:
                    print(f"  ✗ Invalid: Age {age} out of range (16-40)")
                if cgpa < 0.0 or cgpa > 5.0:
                    print(f"  ✗ Invalid: CGPA {cgpa} out of range (0.0-5.0)")

        except ValueError:
            print("  ✗ Invalid: Cannot convert inputs to numbers")
        except Exception as e:
            print(f"  ✗ Error: {e}")


if __name__ == "__main__":
    demonstrate_all_tasks()
