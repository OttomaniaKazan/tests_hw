def calculate_area_and_perimeter_rectangle(length: float, width: float) -> tuple[float, float]:
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

def count_words(number: int) -> list[int]:
    return list(range(1, number + 1))

def vote(votes: list) -> str | None:
    if votes:
        counter_vote = {}
        for vote in votes:
            counter_vote[vote] = counter_vote.get(vote, 0) + 1
        value_max = max(counter_vote.values())
        for key, value in counter_vote.items():
            if value_max == value:
                return f"{key}"
    return None