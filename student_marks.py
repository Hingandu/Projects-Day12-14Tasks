student_names = ["Alice", "Bob", "Charlie", "David", "Eve"]
student_marks = [85, 92, 78, 88, 95]

average_marks = sum(student_marks) / len(student_marks)

for i in range(len(student_names)):
    mark = student_marks[i]
    grade = ""
    if mark >= 90:
        grade = "A"
    elif mark >= 80:
        grade = "B"
    elif mark >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"{student_names[i]}: {mark} – Grade {grade}")

print(f"Average marks: {average_marks:.2f}")
