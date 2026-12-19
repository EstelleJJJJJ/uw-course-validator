import csv


#%%
def time_to_minutes(time_str):
    # 如果输入不是字符串，直接返回 None
    if not isinstance(time_str, str):
        return None

    try:
        parts = time_str.split(":")
        if len(parts) != 2:
            return None

        hours = int(parts[0])
        minutes = int(parts[1])

        if not (0 <= hours < 24 and 0 <= minutes < 60):
            return None

        return hours * 60 + minutes

    except ValueError:
        # Handle invalid numeric values
        return None


#%%
def load_courses(path):

    # Step 1: Initialize an empty list to store all courses 
    courses = []

    # Step 2: Read the CSV file
    with open(path, encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        # Step 3: Iterate through each course
        for row in reader:

            # Clean credits
            credits = (row["credits"] or "").strip()

            # Check for invalid numeric values
            if credits and not credits.isdecimal():
                raise ValueError(f"Invalid credits for SLN {row['sln']}")

            # Convert credits to integers or None
            row["credits"] = int(credits) if credits else None

            # Convert days into a list
            row["days"] = (row["days"] or "").split("|")

            # Convert time strings into minutes
            row["start_time"] = time_to_minutes(row["start_time"])
            row["end_time"] = time_to_minutes(row["end_time"])

            # Store the cleaned course
            courses.append(row)

    # Return all courses
    return courses
