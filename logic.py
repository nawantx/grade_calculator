def calculate_average(assignment, midterm, final_exam):
    return round((assignment + midterm + final_exam) / 3, 2)


def get_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def check_pass_fail(letter_grade):
    if letter_grade == "F":
        return "Fail"
    return "Pass"


def get_performance_message(letter_grade):
    if letter_grade == "A":
        return "Excellent work."
    elif letter_grade == "B":
        return "Good job."
    elif letter_grade == "C":
        return "You are doing okay."
    elif letter_grade == "D":
        return "You should improve your grades."
    else:
        return "You are failing. You need more practice."
