# -------------------------------------------
# Student Grade Analyzer
# -------------------------------------------

# -------- Task 1: Process Scores --------
def process_scores(students):
    """
    Calculates average score of each student
    Returns: {name: average_score}
    """
    averages = {}

    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg

    return averages


# -------- Task 2: Classify Grades --------
def classify_grades(averages):
    """
    Assigns grades based on average marks
    Returns: {name: (average, grade)}
    """

    # grading thresholds (LOCAL variables)
    A_grade = 90
    B_grade = 75
    C_grade = 60

    classified = {}

    for name, avg in averages.items():

        if avg >= A_grade:
            grade = "A"
        elif avg >= B_grade:
            grade = "B"
        elif avg >= C_grade:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


# -------- Task 3: Generate Report --------
def generate_report(classified, passing_avg=70):
    """
    Prints formatted report
    Returns number of students passed
    """

    print("\n===== Student Grade Report =====")

    passed = 0
    total_students = len(classified)

    for name, (avg, grade) in classified.items():

        status = "PASS" if avg >= passing_avg else "FAIL"

        if status == "PASS":
            passed += 1

        print(f"{name:<10} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    failed = total_students - passed

    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


# -------- Main Block --------
if __name__ == "__main__":

    # sample data
    students = {
        "Alice": [85, 90, 84],
        "Bob": [60, 65, 62],
        "Clara": [95, 97, 97]
    }

    # function chaining (output → next function)
    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)
    