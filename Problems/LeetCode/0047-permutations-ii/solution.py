from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 1, 2], [[1, 1, 2], [1, 2, 1], [2, 1, 1]]),
        ([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
        ([1], [[1]]),
        ([0, 0], [[0, 0]]),
        ([2, 2, 2], [[2, 2, 2]]),
        ([1, -1], [[1, -1], [-1, 1]]),
        ([3, 3, 0, 3], [[3, 3, 0, 3], [3, 3, 3, 0], [3, 0, 3, 3], [0, 3, 3, 3]]),
        ([1, 1, 2, 2], [[1, 1, 2, 2], [1, 2, 1, 2], [1, 2, 2, 1], [2, 1, 1, 2], [2, 1, 2, 1], [2, 2, 1, 1]]),
    ]

    passed = 0
    for i, (nums, expected) in enumerate(test_cases, 1):
        result = solution.permuteUnique(nums)
        # Permutations may be returned in any order
        ok = sorted(result) == sorted(expected)
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | nums={nums} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
