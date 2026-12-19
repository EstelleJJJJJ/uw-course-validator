# data validation

#%% credits vaildation
# Rules: 
# 1. lecture credits must be positive integer 
# 2. Quiz section credits could be None 
# 3. only lecture and quiz two types

def validate_credits(credits, section_type):

    # Step 1: Check whether the section type is valid
    if section_type not in ["lecture", "quiz"]:
        return False
    # Step 2: Handle missing credits
    if credits is None:
        return section_type == "quiz"
    # Step 3: Check whether credits are positive integers
    if credits <= 0:
        return False
    # Step 4: Return the validation result
    return True

#%% days validation
def validate_days(days):

    # Step 1: Define all valid weekdays
    valid_days = {"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"}
    # Step 2: Check for missing or empty days
    if not days:
        return False
    # Step 3: Check for duplicate weekdays
    if len(days) != len(set(days)):
        return False
    # Step 4: Check whether all days are valid
    return set(days).issubset(valid_days)


#%% time validation
#Rules:
# 1. start and end times should not be empty
# 2. start time must be smaller than end time 
def validate_time(start_time, end_time):

    
    if start_time is None or end_time is None:
        return False
    
    return start_time < end_time

# %% Duplicate detection
# Rule: sln is distinct so use sln to detect duplication
def has_duplicates(courses):

    seen = set()
    for course in courses:

        sln = course["sln"]

        if sln in seen:
            return True
        seen.add(sln)
    return False

