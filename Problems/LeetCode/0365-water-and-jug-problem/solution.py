class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ((3, 5, 4), True),
        ((2, 6, 5), False),
        ((1, 2, 3), True),
        ((3, 5, 9), False),
        ((3, 5, 8), True),
        ((4, 6, 8), True),
        ((4, 6, 7), False),
        ((1, 1, 2), True),
        ((7, 7, 7), True),
        ((6, 9, 1), False),
        ((13, 11, 1), True),
    ]

    passed = 0
    for i, ((x, y, target), expected) in enumerate(test_cases, 1):
        result = solution.canMeasureWater(x, y, target)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | x={x}, y={y}, target={target} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
