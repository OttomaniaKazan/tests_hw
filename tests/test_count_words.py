import pytest

from task_1.area_perimeter import count_words

@pytest.mark.parametrize(
    'numbers, list_expected',
    (
        (6, [1, 2, 3, 4, 5, 6]),
         (2, [1, 2]),
         (0, []),
    )
)

def test_count_words_with_params(numbers, list_expected):
    assert count_words(numbers) == list_expected