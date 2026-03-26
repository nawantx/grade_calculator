from flask import Flask, render_template, request
from logic import (
    calculate_average,
    get_letter_grade,
    check_pass_fail,
    get_performance_message
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    student_name = request.form["student_name"]
    assignment = float(request.form["assignment"])
    midterm = float(request.form["midterm"])
    final_exam = float(request.form["final_exam"])

    average = calculate_average(assignment, midterm, final_exam)
    letter_grade = get_letter_grade(average)
    pass_fail = check_pass_fail(letter_grade)
    performance_message = get_performance_message(letter_grade)

    return render_template(
        "result.html",
        student_name=student_name,
        assignment=assignment,
        midterm=midterm,
        final_exam=final_exam,
        average=average,
        letter_grade=letter_grade,
        pass_fail=pass_fail,
        performance_message=performance_message
    )


if __name__ == "__main__":
    app.run(debug=True)
