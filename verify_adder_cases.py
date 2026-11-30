"""Calculate reference sums for the six selected 6-bit adder test cases."""

TESTS = [
    ("000000", "000000"),
    ("000001", "000001"),
    ("101010", "010101"),
    ("011111", "000001"),
    ("111111", "000001"),
    ("111111", "111111"),
]

for a, b in TESTS:
    total = int(a, 2) + int(b, 2)
    print(f"{a} + {b} = {total:07b}")
