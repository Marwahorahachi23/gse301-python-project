def check_graduation_eligibility(cgpa, outstanding_courses, is_active):
    if cgpa >= 2.5 and outstanding_courses == 0 and is_active:
        return True, "Student is eligible for graduation."
    else:
        return False, "Student is NOT eligible for graduation."


status, message = check_graduation_eligibility(3.2, 0, True)
print(status)
print(message)
