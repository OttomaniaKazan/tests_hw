import pytest

from task_1.area_perimeter import vote

@pytest.mark.parametrize(
    'votes, max_vote_key_expected',
    (
    ([1, 1, 1, 2, 3], str(1)),
    ([2, 3, 4, 3, 4, 3], str(3)),
    ([], None),
    ([1, 1, 1, 2, 2, 2], str(1)),
    )
)

def test_vote_with_params(votes, max_vote_key_expected):
    assert vote(votes) == max_vote_key_expected