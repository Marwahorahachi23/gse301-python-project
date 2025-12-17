def demonstrate_list_operations():
    print("=" * 60)
    print("LIST OPERATIONS AND SLICING")
    print("=" * 60)

    assignment_scores = [85, 92, 78, 95, 88, 76, 90, 84, 79, 91]

    print(f"Original list of 10 assignment scores: {assignment_scores}")
    print(f"Length of list: {len(assignment_scores)}")
    print(f"Total marks: {sum(assignment_scores)}")
    print(f"Average score: {sum(assignment_scores)/len(assignment_scores):.2f}")

    sorted_scores = sorted(assignment_scores, reverse=True)
    top_3_scores = sorted_scores[:3]
    print(f"\n1. Top 3 scores (sorted descending): {top_3_scores}")
    print(f"   Slicing used: sorted_scores[:3]")

    recent_3_scores = assignment_scores[:3]
    print(f"   Recent 3 scores (first 3 in list): {recent_3_scores}")

    last_5_scores = assignment_scores[-5:]
    print(f"\n2. Last 5 scores: {last_5_scores}")
    print(f"   Slicing used: assignment_scores[-5:]")
    print(f"   Negative indexing positions: {assignment_scores[-5]}, {assignment_scores[-4]}, "
          f"{assignment_scores[-3]}, {assignment_scores[-2]}, {assignment_scores[-1]}")

    every_other_score = assignment_scores[::2]
    print(f"\n3. Every other score (step=2): {every_other_score}")
    print(f"   Slicing used: assignment_scores[::2]")

    print(f"\n4. Additional slicing examples:")

    scores_2_to_7 = assignment_scores[2:7]
    print(f"   Scores from index 2 to 7 (exclusive): {scores_2_to_7}")

    every_third_score = assignment_scores[::3]
    print(f"   Every third score (step=3): {every_third_score}")

    reversed_scores = assignment_scores[::-1]
    print(f"   Reversed scores: {reversed_scores}")

    selected_scores = assignment_scores[1:8:2]
    print(f"   Scores from index 1 to 8, step 2: {selected_scores}")

    print(f"\n5. List manipulation operations:")

    assignment_scores.append(87)
    print(f"   After appending 87: {assignment_scores}")

    assignment_scores.insert(3, 96)
    print(f"   After inserting 96 at index 3: {assignment_scores}")

    assignment_scores.remove(76)
    print(f"   After removing 76: {assignment_scores}")

    popped_score = assignment_scores.pop()
    print(f"   After popping last score ({popped_score}): {assignment_scores}")

    assignment_scores.sort()
    print(f"   Sorted in ascending order: {assignment_scores}")

    assignment_scores.sort(reverse=True)
    print(f"   Sorted in descending order: {assignment_scores}")
