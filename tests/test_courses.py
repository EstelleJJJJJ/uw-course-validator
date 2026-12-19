"""Run from the project root with python3 -m tests.test_courses."""

from src.data_loader import time_to_minutes
from src.validator import validate_credits, validate_days, validate_time, has_duplicates
from src.conflict_checker import has_time_conflict, find_conflicts


def test_time_to_minutes():
    # Valid inputs
    assert time_to_minutes("16:30") == 990
    assert time_to_minutes("08:30") == 510
    assert time_to_minutes("00:00") == 0
    assert time_to_minutes("23:59") == 1439

    # Invalid hours and minutes
    assert time_to_minutes("25:30") is None
    assert time_to_minutes("08:75") is None
    assert time_to_minutes("-1:30") is None

    # Invalid formats
    assert time_to_minutes("abc") is None
    assert time_to_minutes("ab:cd") is None
    assert time_to_minutes("12") is None
    assert time_to_minutes("12:30:45") is None
    assert time_to_minutes("") is None

    # Invalid data types
    assert time_to_minutes(None) is None
    assert time_to_minutes(123) is None


def test_credits():
    assert validate_credits(4, "lecture") is True
    assert validate_credits(5, "lecture") is True
    assert validate_credits(-3, "lecture") is False
    assert validate_credits(0, "lecture") is False
    assert validate_credits(None, "lecture") is False
    assert validate_credits(None, "quiz") is True
    assert validate_credits(-2, "quiz") is False
    assert validate_credits(4, "unknown") is False


def test_days():
    assert validate_days(["Mon", "Wed"]) is True
    assert validate_days(["Fri"]) is True
    assert validate_days(["Mon", "Wed", "Fri"]) is True
    assert validate_days(["Mon", "ABC"]) is False
    assert validate_days(["Mon", "Mon"]) is False
    assert validate_days([]) is False
    assert validate_days([""]) is False
    assert validate_days(None) is False


def test_time():
    # The loader converts each time to minutes or None first.
    assert validate_time(990, 1070) is True
    assert validate_time(510, 560) is True
    assert validate_time(0, 60) is True
    assert validate_time(900, 800) is False
    assert validate_time(900, 900) is False
    assert validate_time(None, 1000) is False
    assert validate_time(500, None) is False


def test_duplicates():
    courses_1 = [{"sln": "20497"}, {"sln": "20498"}, {"sln": "20499"}]
    courses_2 = [{"sln": "20497"}, {"sln": "20498"}, {"sln": "20497"}]

    assert has_duplicates(courses_1) is False
    assert has_duplicates(courses_2) is True
    assert has_duplicates([]) is False
    assert has_duplicates([{"sln": "20497"}]) is False


# Sample courses for the two conflict tests.
course_a = {"days": ["Mon", "Wed"], "start_time": 540, "end_time": 630}
course_b = {"days": ["Wed", "Fri"], "start_time": 600, "end_time": 690}
course_c = {"days": ["Tue", "Thu"], "start_time": 540, "end_time": 630}
course_d = {"days": ["Mon", "Wed"], "start_time": 630, "end_time": 690}
course_e = {"days": ["Mon"], "start_time": 550, "end_time": 580}


def test_has_time_conflict():
    assert has_time_conflict(course_a, course_b) is True
    assert has_time_conflict(course_a, course_c) is False
    assert has_time_conflict(course_a, course_d) is False
    assert has_time_conflict(course_a, course_e) is True
    assert has_time_conflict(course_b, course_a) is True


def test_find_conflicts():
    courses = [course_a, course_b, course_c, course_d, course_e]

    assert find_conflicts(courses) == [(0, 1), (0, 4), (1, 3)]
    assert find_conflicts([]) == []
    assert find_conflicts([course_a]) == []
    assert find_conflicts([course_a, course_c]) == []
    assert find_conflicts([course_a, course_d]) == []


if __name__ == "__main__":
    test_time_to_minutes()
    test_credits()
    test_days()
    test_time()
    test_duplicates()
    test_has_time_conflict()
    test_find_conflicts()
    print("All course tests passed!")
