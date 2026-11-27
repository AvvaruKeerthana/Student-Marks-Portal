def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"


if __name__ == "__main__":
    marks = 85
    grade = calculate_grade(marks)
    print("Student Marks:", marks)
    print("Student Grade:", grade)
