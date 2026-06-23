# Student Performance Ranking System
def calculate_average(scores_list):
    """Returns the average of a list of scores."""
    total = sum(scores_list)
    count = len(scores_list)
    return total / count

def get_grade(average):
    """Returns letter grade and remark based on average using if-elif."""
    if average >= 90:
        return "A", "Excellent"
    elif average >= 80:
        return "B", "Good"
    elif average >= 70:
        return "C", "Average"
    elif average >= 60:
        return "D", "Below Average"
    else:
        return "F", "Fail"

def rank_students(student_data):
    """
    Ranks students by their average score (descending) using nested loops.
    student_data: list of tuples (name, [score1, score2, score3, score4])
    """
    # Calculating average and grade for each student
    students_with_avg = []
    for name, scores in student_data:
        avg = calculate_average(scores)
        grade, remark = get_grade(avg)
        students_with_avg.append((name, avg, grade))
    
    # Sorting using nested loops 
    n = len(students_with_avg)
    for i in range(n):
        for j in range(0, n - i - 1):
            if students_with_avg[j][1] < students_with_avg[j + 1][1]:
                students_with_avg[j], students_with_avg[j + 1] = students_with_avg[j + 1], students_with_avg[j]
    
    # Printing ranked table
    print(f"{'Position':<10}{'Name':<20}{'Average':<10}{'Grade':<10}")
    print("="*50)
    
    for position, (name, avg, grade) in enumerate(students_with_avg, 1):
        print(f"{position:<10}{name:<20}{avg:.2f}{'':<5}{grade:<10}")
    
    print("=="*25 )

if __name__ == "__main__":
    student_data = [
        ("Confidence", [85, 90, 88, 92]),
        ("Kate", [70, 75, 72, 68]),
        ("Glory", [95, 98, 96, 97]),
        ("Favour", [60, 65, 62, 58])
    ]
    
    rank_students(student_data)