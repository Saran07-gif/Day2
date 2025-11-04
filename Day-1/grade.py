student_grades = {
    "Alice": [88, 92, 78],
    "Bob": [75, 80, 85],
    "Charlie": [95, 89, 90]
}
average_grades = {}
for student, grades in student_grades.items():
    average = sum(grades) / len(grades)
    average_grades[student] = average
highest_avg = max(average_grades.values())
lowest_avg = min(average_grades.values())
top_students = [student for student, avg in average_grades.items() if avg == highest_avg]
bottom_students = [student for student, avg in average_grades.items() if avg == lowest_avg]
print("Student Grade Analyzer\n")

for student, avg in average_grades.items():
    print(f"{student}: Average Grade = {avg:.2f}")

print("\nSummary")
print(f"Highest Average Grade: {highest_avg:.2f} - Student(s): {', '.join(top_students)}")
print(f"Lowest Average Grade: {lowest_avg:.2f} - Student(s): {', '.join(bottom_students)}")
