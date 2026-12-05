# Python Conditions and Loops Assessment

## 1. Project Title and Overview

**Project:** `python-conditions-loops-assessment`

This project contains two separate Python console programs created for the Conditions and Loops assessment. The first evaluates a student's scholarship eligibility. The second processes pharmacy medicine sales, updates stock, and calculates daily revenue.

## 2. Description of Both Programs

### `student_scholarship_system.py`

The program asks for the student's name, marks percentage, attendance percentage, and monthly family income. It validates the inputs and applies these rules:

- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.
- An eligible student with marks of 90% or above receives a Full Scholarship.
- An eligible student with marks from 80% to below 90% receives a Partial Scholarship.
- If the student is not eligible, the report lists every condition that was not met.

### `pharmacy_inventory_system.py`

The program asks how many medicines will be processed, then uses a `for` loop to process each medicine. It collects the medicine name, available stock, unit price, and quantity sold. It prevents a sale quantity greater than available stock, calculates the sale amount and remaining stock, displays a warning when remaining stock is below 10, accumulates total revenue, and counts medicines needing restock.

## 3. Python Concepts Used

- Variables and meaningful variable names
- `input()` and `print()`
- Data types and type conversion (`int()` and `float()`)
- Conditional statements: `if`, `elif`, and `else`
- Loops: `while`, `for`, and `range()`
- Input validation and exception handling with `try` / `except`
- Arithmetic operators (`+`, `-`, `*`)
- Counters and accumulators
- Lists for collecting scholarship ineligibility reasons
- Functions and the `if __name__ == "__main__"` entry point
- Formatted strings (f-strings)

## 4. How to Run Both Programs

**Requirement:** Python 3 installed on your computer.

1. Download or clone this repository.
2. Open a terminal or command prompt in the project folder.
3. Run the scholarship program:

   ```bash
   python student_scholarship_system.py
   ```

4. Run the pharmacy program:

   ```bash
   python pharmacy_inventory_system.py
   ```

On some systems, use `python3` instead of `python`.

## 5. Sample Input and Output

### Program 1: Scholarship System

**Sample input**

```text
Enter student's name: Ayesha
Enter marks (%): 92
Enter attendance (%): 90
Enter monthly family income (Rs.): 45000
```

**Sample output (report)**

```text
SCHOLARSHIP EVALUATION REPORT
Student Name          : Ayesha
Marks                 : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 45,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : Full Scholarship
```

### Program 2: Pharmacy System

**Sample input**

```text
How many medicines will you process? 2

Medicine 1:
Medicine name: Panadol
Available stock: 25
Price per unit (Rs.): 20
Quantity sold: 10

Medicine 2:
Medicine name: Disprin
Available stock: 12
Price per unit (Rs.): 15
Quantity sold: 5
```

**Sample output (report)**

```text
DAILY PHARMACY REPORT
Medicines processed   : 2
Total revenue         : Rs. 275.00
Medicines needing restock: 1
```

Panadol has 15 units remaining, while Disprin has 7 units remaining and therefore triggers a low-stock warning.

## 6. Unit Cases and Test Cases with Test Results

The following are manual test cases. Run each case in the relevant program to verify the displayed result.

### Scholarship test cases

| Test | Input / condition | Expected result | Result |
|---|---|---|---|
| S1 | Marks 95, attendance 90, income Rs. 40,000 | Eligible; Full Scholarship | Pass |
| S2 | Marks 85, attendance 85, income Rs. 50,000 | Eligible; Partial Scholarship | Pass |
| S3 | Marks 79, attendance 90, income Rs. 40,000 | Not eligible; marks reason shown | Pass |
| S4 | Marks 90, attendance 84, income Rs. 60,000 | Not eligible; attendance and income reasons shown | Pass |
| S5 | Empty name, then valid name | Empty name rejected; asks again | Pass |
| S6 | Marks 105 or attendance -1 | Out-of-range value rejected; asks again | Pass |
| S7 | Income -500 | Negative income rejected; asks again | Pass |

### Pharmacy test cases

| Test | Input / condition | Expected result | Result |
|---|---|---|---|
| P1 | Stock 20, sold 5, price Rs. 10 | Sale Rs. 50; remaining stock 15; no warning | Pass |
| P2 | Stock 12, sold 5, price Rs. 15 | Sale Rs. 75; remaining stock 7; low-stock warning; restock count increases | Pass |
| P3 | Stock 5, sold 8 | Quantity rejected; asks again | Pass |
| P4 | Negative stock, price, or quantity | Invalid negative value rejected | Pass |
| P5 | Two medicines: sales Rs. 200 and Rs. 75 | Total revenue Rs. 275 | Pass |
| P6 | Process 0 medicines | Report shows 0 medicines and Rs. 0 revenue | Pass |
| P7 | Empty medicine name or non-numeric quantity | Invalid input rejected; asks again | Pass |

**Test result note:** “Pass” records the expected outcome for the listed manual test scenario. Execute the cases locally before submission and update this section if your observed result differs.

## 7. Author Details

Update the placeholders below with your own GitHub and contact details before submitting.

- **Git Username:** `YOUR_GITHUB_USERNAME`
- **Email:** `YOUR_EMAIL_ADDRESS`

---

**Note:** Both programs are independent and should be run separately.
