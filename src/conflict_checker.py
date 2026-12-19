# %% Course conflict detection

def has_time_conflict(course_a, course_b):

    # Convert course days into sets
    days_a = set(course_a["days"])
    days_b = set(course_b["days"])

    # Common weekdays
    common_days = days_a & days_b

    # Return False if there are no common weekdays
    if not common_days:
        return False

    # Extract start and end times
    start_a = course_a["start_time"]
    end_a = course_a["end_time"]

    start_b = course_b["start_time"]
    end_b = course_b["end_time"]

    # Check whether the time intervals overlap
    return start_a < end_b and start_b < end_a


# %% Find all course conflicts

def find_conflicts(courses):
    # Initialize an empty list to store the conflicted courses 
    conflicts = []

    for i in range(len(courses)):

        # Compare with subsequent courses
        for j in range(i + 1, len(courses)):

            # Retrieve two course dictionaries
            course_a = courses[i]
            course_b = courses[j]

            if has_time_conflict(course_a, course_b):

                # Store the indices of conflicting courses
                conflicts.append((i, j))

    return conflicts


