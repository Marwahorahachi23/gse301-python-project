def calculate_grade(score):
    if score < 0 or score > 100:
        return "Invalid score"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    elif score >= 50:
        return "E"
    else:
        return "F"


def provide_feedback(grade):
    match grade:
        case "A":
            feedback = "Excellent! Outstanding performance!"
        case "B":
            feedback = "Very Good! Keep up the good work!"
        case "C":
            feedback = "Good! Room for improvement."
        case "D":
            feedback = "Satisfactory. Need to work harder."
        case "E":
            feedback = "Passing. Significant improvement needed."
        case "F":
            feedback = "Failed. Please seek academic counseling."
        case _:
            feedback = "Invalid grade provided."
    return feedback


def grade_and_feedback_system():
    print("=" * 60)
    print("GRADING AND FEEDBACK SYSTEM")
    print("=" * 60)

    while True:
        try:
            score_input = input("\nEnter student's score (0-100) or 'quit' to exit: ")

            if score_input.lower() == 'quit':
                print("Exiting grading system...")
                break

            score = float(score_input)

            if score < 0 or score > 100:
                print("Error: Score must be between 0 and 100")
                continue

            grade = calculate_grade(score)
            feedback = provide_feedback(grade)

            print(f"\n{'='*40}")
            print(f"Score: {score:.1f}")
            print(f"Grade: {grade}")
            print(f"Feedback: {feedback}")
            print(f"{'='*40}")

        except ValueError:
            print("Error: Please enter a valid number")
