from typing import Dict, List


class Solution:
    def keywordIndex(self, docs: List[str]) -> Dict[str, Dict[int, int]]:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (
            ["Hello world", "world of python", "python is a snake"],
            {
                "Hello": {0: 1},
                "world": {0: 1, 1: 1},
                "of": {1: 1},
                "python": {1: 1, 2: 1},
                "is": {2: 1},
                "a": {2: 1},
                "snake": {2: 1},
            },
        ),
        (["a a b", "b a"], {"a": {0: 2, 1: 1}, "b": {0: 1, 1: 1}}),
        (["Python python"], {"Python": {0: 1}, "python": {0: 1}}),
        (["word"], {"word": {0: 1}}),
        ([], {}),
        (["x", "x", "x"], {"x": {0: 1, 1: 1, 2: 1}}),
        (["the cat the hat", "a hat", "the end"], {"the": {0: 2, 2: 1}, "cat": {0: 1}, "hat": {0: 1, 1: 1}, "a": {1: 1}, "end": {2: 1}}),
    ]

    passed = 0
    for i, (docs, expected) in enumerate(test_cases, 1):
        result = solution.keywordIndex(docs)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        shown = None if result is None else {w: dict(m) for w, m in result.items()}
        print(f"Test case {i}: {status} | docs={docs} | expected={expected} | got={shown}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
