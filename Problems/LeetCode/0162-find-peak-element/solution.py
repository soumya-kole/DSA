from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        pass


if __name__ == "__main__":
    solution = Solution()

    # Any peak index is accepted, so each expected value is the set of all valid answers.
    test_cases = [
        ([1, 2, 3, 1], {2}),
        ([1, 2, 1, 3, 5, 6, 4], {1, 5}),
        ([1], {0}),
        ([1, 2], {1}),
        ([2, 1], {0}),
        ([1, 2, 3, 4, 5], {4}),
        ([5, 4, 3, 2, 1], {0}),
        ([3, 1, 2], {0, 2}),
        ([1, 3, 2, 4, 1], {1, 3}),
        ([-(2**31), 2**31 - 1], {1}),
    ]

    passed = 0
    for i, (nums, expected) in enumerate(test_cases, 1):
        result = solution.findPeakElement(nums)
        ok = result in expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | nums={nums} | expected one of {sorted(expected)} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
