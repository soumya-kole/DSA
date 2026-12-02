from typing import List


class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (
            [
                [110, 5, 112, 113, 114],
                [210, 211, 5, 213, 214],
                [310, 311, 3, 313, 314],
                [410, 411, 412, 5, 414],
                [5, 1, 512, 3, 3],
                [610, 4, 1, 613, 614],
                [710, 1, 2, 713, 714],
                [810, 1, 2, 1, 1],
                [1, 1, 2, 2, 2],
                [4, 1, 4, 4, 1014],
            ],
            [
                [0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0],
                [110, 0, 0, 0, 114],
                [210, 0, 0, 0, 214],
                [310, 0, 0, 113, 314],
                [410, 0, 0, 213, 414],
                [610, 211, 112, 313, 614],
                [710, 311, 412, 613, 714],
                [810, 411, 512, 713, 1014],
            ],
        ),
        (
            [
                [1, 3, 5, 5, 2],
                [3, 4, 3, 3, 1],
                [3, 2, 4, 5, 2],
                [2, 4, 4, 5, 5],
                [1, 4, 4, 1, 1],
            ],
            [
                [1, 3, 0, 0, 0],
                [3, 4, 0, 5, 2],
                [3, 2, 0, 3, 1],
                [2, 4, 0, 5, 2],
                [1, 4, 3, 1, 1],
            ],
        ),
        (
            [
                [1, 1, 1],
                [2, 2, 2],
                [3, 3, 3],
            ],
            [
                [0, 0, 0],
                [0, 0, 0],
                [0, 0, 0],
            ],
        ),
        (
            [
                [1, 2, 3],
                [4, 5, 6],
                [7, 8, 9],
            ],
            [
                [1, 2, 3],
                [4, 5, 6],
                [7, 8, 9],
            ],
        ),
    ]

    passed = 0
    for i, (board, expected) in enumerate(test_cases, 1):
        actual = solution.candyCrush(board)
        ok = actual == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | expected={expected} | got={actual}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
