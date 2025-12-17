students_scores = {
    "John": {"Python": 85, "Statistics": 78, "Algorithms": 90},
    "Jane": {"Python": 72, "Statistics": 88, "Algorithms": 91},
    "Bob": {"Python": 65, "Statistics": 70, "Algorithms": 68},
    "Alice": {"Python": 80, "Statistics": 75, "Algorithms": 82}
}

averages = {}

for name, courses in students_scores.items():
    average_score = sum(courses.values()) / len(courses)
    averages[name] = average_score
    print(f"{name}: {average_score:.2f}")

print("\nStudents who scored above 70 in all courses:")
for name, courses in students_scores.items():
    if all(score > 70 for score in courses.values()):
        print(name)
