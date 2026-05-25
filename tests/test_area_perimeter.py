import pytest

from task_1.area_perimeter import calculate_area_and_perimeter_rectangle

@pytest.mark.parametrize(
    "length, width, expected_area, expected_perimeter",
    (
        (5, 3, 15, 16),
        (10, 2, 20, 24),
        (7.5, 4.2, 31.5, 23.4),
    )
)

def test_calculate_area_and_perimeter_rectangle_with_params(length, width, expected_area, expected_perimeter):
    assert calculate_area_and_perimeter_rectangle(length, width) == (expected_area, expected_perimeter)