class MedianFinder:

    def __init__(self):
        pass

    def add_number(self, num: int) -> None:
        pass

    def find_median(self) -> float:
        pass


if __name__ == "__main__":
    test_cases = [
        (
            ["MedianFinder", "add_number", "add_number", "add_number", "add_number", "find_median"],
            [[], [5], [1], [9], [7], []],
            [None, None, None, None, None, 6.0],
        ),
        (
            ["MedianFinder", "add_number", "add_number", "find_median", "add_number", "find_median"],
            [[], [1], [2], [], [3], []],
            [None, None, None, 1.5, None, 2],
        ),
        (
            ["MedianFinder", "add_number", "find_median", "add_number", "find_median",
             "add_number", "find_median", "add_number", "find_median"],
            [[], [5], [], [1], [], [9], [], [7], []],
            [None, None, 5, None, 3.0, None, 5, None, 6.0],
        ),
        (
            ["MedianFinder", "add_number", "find_median"],
            [[], [0], []],
            [None, None, 0],
        ),
        (
            ["MedianFinder", "add_number", "add_number", "find_median", "add_number", "find_median"],
            [[], [2], [2], [], [2], []],
            [None, None, None, 2.0, None, 2],
        ),
        (
            ["MedianFinder", "add_number", "find_median", "add_number", "find_median", "add_number",
             "find_median", "add_number", "find_median", "add_number", "find_median"],
            [[], [5], [], [4], [], [3], [], [2], [], [1], []],
            [None, None, 5, None, 4.5, None, 4, None, 3.5, None, 3],
        ),
        (
            ["MedianFinder", "add_number", "find_median", "add_number", "find_median", "add_number",
             "find_median", "add_number", "find_median"],
            [[], [-1], [], [-2], [], [-3], [], [-4], []],
            [None, None, -1, None, -1.5, None, -2, None, -2.5],
        ),
        (
            ["MedianFinder", "add_number", "add_number", "find_median", "add_number", "add_number",
             "find_median", "add_number", "find_median", "add_number", "find_median"],
            [[], [6], [10], [], [2], [6], [], [5], [], [0], []],
            [None, None, None, 8.0, None, None, 6.0, None, 6, None, 5.5],
        ),
    ]

    passed = 0
    for i, (operations, arguments, expected) in enumerate(test_cases, 1):
        obj = MedianFinder()
        result = [None]
        for op, args in zip(operations[1:], arguments[1:]):
            result.append(getattr(obj, op)(*args))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | operations={operations} | arguments={arguments} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
