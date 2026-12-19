from pathlib import Path

from src.data_loader import load_courses

from src.validator import (
    validate_credits,
    validate_days,
    validate_time,
    has_duplicates
)

from src.conflict_checker import find_conflicts

def main():

    # Locate the CSV file
    path = Path(__file__).resolve().parent / "data" / "courses.csv"

    # Load and clean course data
    courses = load_courses(path)

    print(f"Loaded {len(courses)} sections")

    # Validate each course
    for row in courses:

        # Check required fields
        if not row["sln"] or not row["course_code"]:
            print("Missing SLN or course code")
            return

        # Validate credits
        if not validate_credits(row["credits"], row["section_type"]):
            print("Invalid credits or section type", row["sln"])
            return

        # Validate weekdays
        if not validate_days(row["days"]):
            print("Invalid days", row["sln"])
            return

        # Validate times
        if not validate_time(row["start_time"], row["end_time"]):
            print("Invalid time", row["sln"])
            return

    # Check for duplicate records
    if has_duplicates(courses):
        print("Duplicate SLN")
        return

    # Detect time conflicts
    conflicts = find_conflicts(courses)

    print(f"Conflicts found: {len(conflicts)}")

    for i, j in conflicts:
        print(courses[i]["sln"], "<->", courses[j]["sln"])

if __name__ == "__main__":
    main()