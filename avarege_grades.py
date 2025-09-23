def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

student_names = ["Moses", "Patric", "Emmanuel", "Current offline", "Rocky"]
student_marks = [95, 82, 67, 74, 89]

for i in range(len(student_names)):
    mark = student_marks[i]
    grade = calculate_grade(mark)
    print(f"{student_names[i]}: {mark} – Grade {grade}")



