from grade import calculate_grade


def test_grade_a():
    assert calculate_grade(95) == "A"


def test_grade_b():
    assert calculate_grade(80) == "B"


def test_grade_c():
    assert calculate_grade(60) == "C"


def test_grade_fail():
    assert calculate_grade(30) == "Fail"
