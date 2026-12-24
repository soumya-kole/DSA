from typing import List


class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (([34, 23, 1, 24, 75, 33, 54, 8], 60), 58),
        (([10, 20, 30], 15), -1),
        (([1, 1], 3), 2),
        (([1, 1], 2), -1),
        (([5], 10), -1),
        (([10, 20, 30], 31), 30),
        (([1, 2, 3, 4], 8), 7),
        (([1000, 1000], 2000), -1),
        (([1000, 999], 2000), 1999),
        (([5, 5, 5, 5], 11), 10),
        (
            (
                [254, 914, 110, 900, 147, 441, 209, 122, 571, 942, 136, 350, 160, 127, 178, 839, 201, 386, 462, 45,
                 735, 467, 153, 415, 875, 282, 204, 534, 639, 994, 284, 320, 865, 468, 1, 838, 275, 370, 295, 574,
                 309, 268, 415, 385, 786, 62, 359, 78, 854, 944],
                200,
            ),
            198,
        ),
    ]

    passed = 0
    for i, ((nums, k), expected) in enumerate(test_cases, 1):
        shown = list(nums)
        result = solution.twoSumLessThanK(list(nums), k)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | nums={shown}, k={k} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
