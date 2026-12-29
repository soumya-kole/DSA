from typing import List


class Solution:
    def answerQueries(self, queries: List[List[int]], N: int) -> List[int]:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (([[2, 3], [1, 2], [2, 1], [2, 3], [2, 2]], 5), [-1, 2, -1, 2]),
        (([[2, 1]], 1), [-1]),
        (([[1, 1], [2, 1]], 1), [1]),
        (([[1, 1], [1, 2]], 2), []),
        (([[1, 2], [1, 2], [2, 1], [2, 3]], 3), [2, -1]),
        (([[1, 5], [2, 1], [2, 5], [1, 3], [2, 1], [2, 4]], 5), [5, 5, 3, 5]),
        (([[1, 9], [1, 7], [1, 4], [2, 1], [2, 5], [2, 8], [2, 10]], 10), [4, 7, 9, -1]),
        (([[1, 999999999], [2, 1], [2, 1000000000]], 1000000000), [999999999, -1]),
    ]

    passed = 0
    for i, ((queries, N), expected) in enumerate(test_cases, 1):
        result = solution.answerQueries(queries, N)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | queries={queries}, N={N} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
