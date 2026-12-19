# Course Schedule Checker

I built this project to practice Python by checking a class schedule for time conflicts.

The program reads [a sample schedule](data/courses.csv) and checks credits, days, and meeting times. It also checks for duplicate section numbers (SLNs).

Two classes conflict if they meet on the same day and overlap. If one ends at 10:00 and the next starts at 10:00, both fit.

## Run the program

Run this command in the project folder.

```bash
python3 main.py
```

The sample uses four sections from the [UW Winter 2027 statistics schedule](https://www.washington.edu/students/timeschd/pub/WIN2027/stat.html).

```text
Loaded 4 sections
Conflicts found: 0
```

## Run the tests

```bash
python3 -m tests.test_courses
```

## AI use

I used ChatGPT to learn Python and debug errors. It also generated code for the conflict checker, main program, and tests, and helped write this README.
