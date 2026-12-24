from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (([1, 1, 1], 2), 2),
        (([1, 2, 3], 3), 2),
        (([1], 1), 1),
        (([1], 0), 0),
        (([1, -1, 0], 0), 3),
        (([0, 0, 0], 0), 6),
        (([-1, -1, 1], 0), 1),
        (([3, 4, 7, 2, -3, 1, 4, 2], 7), 4),
        (([1, 2, 1, 2, 1], 3), 4),
        (([-1, -1, -1], -2), 2),
    ]

    passed = 0
    for i, ((nums, k), expected) in enumerate(test_cases, 1):
        result = solution.subarraySum(nums, k)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | nums={nums}, k={k} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
