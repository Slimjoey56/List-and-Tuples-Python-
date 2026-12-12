"""Data cleaning: remove out-of-range readings from a sorted list.

Fixes a bug in the original version, which deleted from start + 1 and so kept
one invalid value (350) at the end of the list.
"""

MIN_VALID = 100
MAX_VALID = 200


def remove_outliers(data: list[int]) -> None:
    """Remove values outside MIN_VALID..MAX_VALID from a *sorted* list, in place.

    Because the list is sorted, every low outlier is at the front and every high
    outlier at the back, so two slice deletions are enough. That is much cheaper
    than deleting items one by one.
    """
    # Find the first value worth keeping; everything before it is too low.
    # If no value is high enough, delete everything.
    stop = len(data)
    for index, value in enumerate(data):
        if value >= MIN_VALID:
            stop = index
            break
    del data[:stop]

    # Walk backwards to the last value worth keeping; everything after it is too high.
    start = 0
    for index in range(len(data) - 1, -1, -1):
        if data[index] <= MAX_VALID:
            start = index + 1  # first position to delete
            break
    del data[start:]


if __name__ == "__main__":
    readings = [4, 5, 104, 105, 110, 120, 130, 130, 150,
                160, 170, 183, 185, 187, 188, 191, 350, 360]
    remove_outliers(readings)
    print(readings)  # [104, 105, ..., 191]
