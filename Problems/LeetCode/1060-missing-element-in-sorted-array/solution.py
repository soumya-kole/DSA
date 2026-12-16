from typing import List


class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (([4, 7, 9, 10], 1), 5),
        (([4, 7, 9, 10], 3), 8),
        (([1, 2, 4], 3), 6),
        (([5], 1), 6),
        (([5], 100), 105),
        (([1, 2, 3, 4], 2), 6),
        (([4, 7, 9, 10], 2), 6),
        (([4, 7, 9, 10], 4), 11),
        (([1, 5], 3), 4),
        (([1, 5], 4), 6),
    ]

    passed = 0
    for i, ((nums, k), expected) in enumerate(test_cases, 1):
        result = solution.missingElement(nums, k)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | nums={nums}, k={k} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
