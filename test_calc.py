from calc import average


def test_average_empty():
    result = average([])
    assert isinstance(result, float)
    assert result == 0.0


def test_average_values():
    assert average([1, 2, 3]) == 2
    assert average([1, 2]) == 1.5

# retrigger after repo added to triage scope
