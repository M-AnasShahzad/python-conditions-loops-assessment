"""
Student Scholarship Eligibility System
Checks scholarship eligibility using marks, attendance, and family income.
"""

def get_non_empty_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Name cannot be empty. Please try again.")


def get_percentage(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Please enter a percentage between 0 and 100.")
        except ValueError:
            print("Invalid input. Enter a number, such as 85 or 85.5.")


def get_non_negative_income(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Income cannot be negative.")
        except ValueError:
            print("Invalid input. Enter a valid amount.")


def main():
    print("=" * 45)
    print("      STUDENT SCHOLARSHIP EVALUATION")
    print("=" * 45)

    student_name = get_non_empty_name("Enter student's name: ")
    marks = get_percentage("Enter marks (%): ")
    attendance = get_percentage("Enter attendance (%): ")
    monthly_income = get_non_negative_income("Enter monthly family income (Rs.): ")

    reasons = []

    # Check each eligibility condition so that every failure is reported.
    if marks < 80:
        reasons.append("Marks are below the required 80%.")
    if attendance < 85:
        reasons.append("Attendance is below the required 85%.")
    if monthly_income > 50000:
        reasons.append("Monthly family income is above Rs. 50,000.")

    print("\n" + "=" * 45)
    print("          SCHOLARSHIP EVALUATION REPORT")
    print("=" * 45)
    print(f"Student Name          : {student_name}")
    print(f"Marks                 : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {monthly_income:,.2f}")

    if not reasons:
        print("Eligibility Status    : ELIGIBLE")
        if marks >= 90:
            print("Scholarship Award     : Full Scholarship")
        else:
            print("Scholarship Award     : Partial Scholarship")
    else:
        print("Eligibility Status    : NOT ELIGIBLE")
        print("Scholarship Award     : None")
        print("Reason(s):")
        for reason in reasons:
            print(f"- {reason}")

    print("=" * 45)


if __name__ == "__main__":
    main()
