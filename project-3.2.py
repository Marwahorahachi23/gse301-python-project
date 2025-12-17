def demonstrate_set_operations():
    print("\n" + "=" * 60)
    print("SET OPERATIONS")
    print("=" * 60)

    students = [
        "John Doe", "Jane Smith", "Bob Johnson", "Alice Williams",
        "Charlie Brown", "Emma Davis", "Frank Miller", "Grace Wilson",
        "Henry Taylor", "Ivy Anderson"
    ]

    set_pass = {
        "John Doe", "Jane Smith", "Bob Johnson", "Alice Williams",
        "Emma Davis", "Frank Miller", "Grace Wilson"
    }

    set_merit = {
        "Jane Smith", "Alice Williams", "Emma Davis",
        "Henry Taylor", "Ivy Anderson"
    }

    print("Student Population:")
    print(f"  Total students: {len(students)}")
    print(f"  Students: {', '.join(students)}")

    print(f"\nSet 1 - Students who passed Python:")
    print(f"  Count: {len(set_pass)}")
    print(f"  Students: {', '.join(sorted(set_pass))}")

    print(f"\nSet 2 - Students with CGPA above 4.0:")
    print(f"  Count: {len(set_merit)}")
    print(f"  Students: {', '.join(sorted(set_merit))}")

    intersection_set = set_pass.intersection(set_merit)
    print(f"\n1. INTERSECTION (passed AND have merit):")
    print(f"   Operation: set_pass ∩ set_merit")
    print(f"   Count: {len(intersection_set)}")
    print(f"   Students: {', '.join(sorted(intersection_set)) if intersection_set else 'None'}")

    intersection_alt = set_pass & set_merit
    print(f"   Using & operator: {intersection_alt == intersection_set}")

    union_set = set_pass.union(set_merit)
    print(f"\n2. UNION (all distinct students in both sets):")
    print(f"   Operation: set_pass ∪ set_merit")
    print(f"   Count: {len(union_set)}")
    print(f"   Students: {', '.join(sorted(union_set))}")

    union_alt = set_pass | set_merit
    print(f"   Using | operator: {union_alt == union_set}")

    difference_set = set_pass.difference(set_merit)
    print(f"\n3. DIFFERENCE (passed but NO merit):")
    print(f"   Operation: set_pass - set_merit")
    print(f"   Count: {len(difference_set)}")
    print(f"   Students: {', '.join(sorted(difference_set)) if difference_set else 'None'}")

    difference_alt = set_pass - set_merit
    print(f"   Using - operator: {difference_alt == difference_set}")

    print(f"\n4. ADDITIONAL SET OPERATIONS:")

    symmetric_diff = set_pass.symmetric_difference(set_merit)
    print(f"   Symmetric Difference (either/or but not both):")
    print(f"     Count: {len(symmetric_diff)}")
    print(f"     Students: {', '.join(sorted(symmetric_diff))}")

    print(f"\n   Set Relationships:")
    print(f"     Is set_pass a subset of union_set? {set_pass.issubset(union_set)}")
    print(f"     Is union_set a superset of set_merit? {union_set.issuperset(set_merit)}")
    print(f"     Are the sets disjoint? {set_pass.isdisjoint(set_merit)}")

    reverse_diff = set_merit.difference(set_pass)
    print(f"\n   Students with merit but didn't pass Python:")
    print(f"     Count: {len(reverse_diff)}")
    print(f"     Students: {', '.join(sorted(reverse_diff)) if reverse_diff else 'None'}")

    print(f"\n5. SET MANIPULATION EXAMPLES:")

    set_pass.add("Jack Robinson")
    print(f"   After adding 'Jack Robinson' to passed set:")
    print(f"     New count: {len(set_pass)}")

    set_merit.discard("Ivy Anderson")
    print(f"   After removing 'Ivy Anderson' from merit set:")
    print(f"     New count: {len(set_merit)}")

    new_merit_students = ["Jack Robinson", "Karen Lewis"]
    set_merit.update(new_merit_students)
    print(f"   After updating merit set with {new_merit_students}:")
    print(f"     New count: {len(set_merit)}")
