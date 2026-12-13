from typing import List


class Solution:
    def calcEquation(
        self, equations: List[List[str]], values: List[float], queries: List[List[str]]
    ) -> List[float]:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (
            (
                [["a", "b"], ["b", "c"]],
                [2.0, 3.0],
                [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]],
            ),
            [6.0, 0.5, -1.0, 1.0, -1.0],
        ),
        (
            (
                [["a", "b"], ["b", "c"], ["bc", "cd"]],
                [1.5, 2.5, 5.0],
                [["a", "c"], ["c", "b"], ["bc", "cd"], ["cd", "bc"]],
            ),
            [3.75, 0.4, 5.0, 0.2],
        ),
        (
            (
                [["a", "b"]],
                [0.5],
                [["a", "b"], ["b", "a"], ["a", "c"], ["x", "y"]],
            ),
            [0.5, 2.0, -1.0, -1.0],
        ),
        (
            (
                [["a", "b"], ["c", "d"], ["b", "c"]],
                [2.0, 4.0, 3.0],
                [["a", "d"], ["d", "a"], ["b", "d"], ["d", "d"], ["a", "c"]],
            ),
            [24.0, 1 / 24, 12.0, 1.0, 6.0],
        ),
        (
            (
                [["x1", "x2"], ["x3", "x4"]],
                [5.0, 0.25],
                [["x1", "x3"], ["x4", "x3"], ["x2", "x1"]],
            ),
            [-1.0, 4.0, 0.2],
        ),
    ]

    passed = 0
    for i, ((equations, values, queries), expected) in enumerate(test_cases, 1):
        result = solution.calcEquation(equations, values, queries)
        ok = result is not None and len(result) == len(expected) and all(
            abs(r - e) < 1e-5 for r, e in zip(result, expected)
        )
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(
            f"Test case {i}: {status} | equations={equations}, values={values}, "
            f"queries={queries} | expected={expected} | got={result}"
        )

    print(f"\n{passed}/{len(test_cases)} test cases passed")
