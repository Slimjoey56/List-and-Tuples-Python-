"""Edge-case tests for the outlier-removal routine in data_cleaning_project.py.

Good tests try the awkward inputs as well as the normal one: an empty list,
no outliers at all, outliers only at one end, and nothing valid.
"""

from data_cleaning_project import remove_outliers

VALID = [104, 105, 110, 120, 130, 130, 150, 160, 170, 183, 185, 187, 188, 191]

test_cases = {
    "normal data": ([4, 5] + VALID + [350, 360], VALID),
    "empty list": ([], []),
    "no outliers": (VALID.copy(), VALID),
    "only low outliers": ([4, 5] + VALID, VALID),
    "only high outliers": (VALID + [350, 360], VALID),
    "nothing valid": ([4, 5, 350, 360], []),
}

for name, (data, expected) in test_cases.items():
    remove_outliers(data)
    status = "PASS" if data == expected else f"FAIL (got {data})"
    print(f"{name:<20} {status}")
