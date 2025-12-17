student_names = [
    "John Doe",
    "Jane Smith", 
    "Bob Johnson",
    "Alice Williams",
    "Charlie Brown"
]

student_profiles = {
    "TECH/2025/001": {
        "name": "John Doe",
        "age": 21,
        "cgpa": 3.75,
        "is_active": True,
        "courses": ["Python Programming", "Statistics", "Data Structures"],
        "grades": {"Python Programming": "A", "Statistics": "B", "Data Structures": "A"}
    },
    "TECH/2025/002": {
        "name": "Jane Smith",
        "age": 22,
        "cgpa": 3.92,
        "is_active": True,
        "courses": ["Python Programming", "Statistics", "Algorithms", "Database Systems"],
        "grades": {"Python Programming": "A", "Statistics": "A-", "Algorithms": "B+", "Database Systems": "A"}
    },
    "TECH/2025/003": {
        "name": "Bob Johnson",
        "age": 20,
        "cgpa": 3.45,
        "is_active": False,
        "courses": ["Python Programming", "Statistics"],
        "grades": {"Python Programming": "B", "Statistics": "C+"}
    },
    "TECH/2025/004": {
        "name": "Alice Williams",
        "age": 23,
        "cgpa": 3.88,
        "is_active": True,
        "courses": ["Python Programming", "Statistics", "Machine Learning"],
        "grades": {"Python Programming": "A-", "Statistics": "B+", "Machine Learning": "A"}
    },
    "TECH/2025/005": {
        "name": "Charlie Brown",
        "age": 21,
        "cgpa": 3.65,
        "is_active": True,
        "courses": ["Python Programming", "Statistics", "Web Development"],
        "grades": {"Python Programming": "B+", "Statistics": "B", "Web Development": "A-"}
    }
}

unique_courses = set()
for profile in student_profiles.values():
    unique_courses.update(profile["courses"])

unique_courses = {
    "Python Programming",
    "Statistics", 
    "Data Structures",
    "Algorithms",
    "Database Systems",
    "Machine Learning",
    "Web Development"
}

department_info = ("Religion department", "Faculty of Technology", 2025)

def display_student_data():
    print("=" * 60)
    print("STUDENT DATA MANAGEMENT SYSTEM")
    print("=" * 60)
    
    print("\n1. LIST OF STUDENT NAMES:")
    for i, name in enumerate(student_names, 1):
        print(f"    {i}. {name}")
    
    print("\n2. STUDENT PROFILES:")
    for matric, profile in student_profiles.items():
        print(f"\n    Matric: {matric}")
        print(f"    Name: {profile['name']}")
        print(f"    Age: {profile['age']}")
        print(f"    CGPA: {profile['cgpa']}")
        print(f"    Active: {'Yes' if profile['is_active'] else 'No'}")
        print(f"    Courses: {', '.join(profile['courses'])}")
        print(f"    Grades: {profile['grades']}")
    
    print(f"\n3. UNIQUE COURSES OFFERED ({len(unique_courses)} courses):")
    for course in sorted(unique_courses):
        print(f"    • {course}")
    
    print("\n4. DEPARTMENT INFORMATION (Immutable Tuple):")
    print(f"    Department: {department_info[0]}")
    print(f"    Faculty: {department_info[1]}")
    print(f"    Year: {department_info[2]}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    display_student_data()
    
    print("\n" + "=" * 60)
    print("ADDITIONAL DATA ACCESS EXAMPLES:")
    print("=" * 60)
    
    print(f"\nAccessing student with matric 'TECH/2025/001':")
    student = student_profiles["TECH/2025/001"]
    print(f"Name: {student['name']}")
    print(f"Python Grade: {student['grades'].get('Python Programming', 'Not registered')}")
    
    print(f"\nIs 'Python Programming' offered? {'Yes' if 'Python Programming' in unique_courses else 'No'}")
    
    print(f"\nDepartment Info (Tuple): {department_info}")
    print("Note: Tuples are immutable - department_info[0] = 'New Dept' would raise an error")