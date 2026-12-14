# Student Grade Analyzer Using Python

A beginner-friendly command-line project that collects student marks, calculates academic performance, assigns grades, and displays individual and class reports.

## Features

- Accepts a student's name, roll number, subject names, and marks.
- Validates input and restricts marks to 0–100.
- Calculates total and average marks.
- Assigns grades using a simple grading scale.
- Determines PASS/FAIL status. A student passes only if they score at least 40 in every subject.
- Displays an individual report and a class summary for the current run.

## Concepts used

| Python concept | Where it is used |
|---|---|
| Variables and constants | Student details, marks, `PASS_MARK`, `MAX_MARK` |
| Data types | Strings, integers, floats, dictionaries, lists |
| Conditionals | Menu choices, grade calculation, pass/fail |
| Loops | Input validation, subject collection, report display |
| Functions | Separate functions for input, calculations, and reports |
| Lists | Stores multiple student records |
| Dictionaries | Stores each student's details and subject marks |

## Requirements

- Python 3.8 or later
- VS Code, IDLE, or Google Colab

No third-party packages are required.

## Run locally

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## Grading scale

| Average | Grade |
|---:|:---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 40–49.99 | E |
| Below 40 | F |

**Pass rule:** Every subject mark must be at least 40 for the overall status to be PASS. A good average does not override a failed subject.

## Example

For marks of Mathematics = 85, Python = 92, and English = 78:

- Total: 255/300
- Average: 85.00%
- Grade: A
- Result: PASS

## Project structure

```text
student-grade-analyzer/
├── main.py
└── README.md
```

## Limitations and possible improvements

- Records are stored only while the program is running; they are not saved after exit.
- The grading scale and pass mark are simple example rules and can be adjusted to match an institution's policy.
- Future improvements could include CSV export, file-based storage, a graphical interface, and editing/deleting student records.
