class Solution:
    def nextPalindrome(self, num: str) -> str:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("1221", "2112"),
        ("32123", ""),
        ("45544554", "54455445"),
        ("1", ""),
        ("11", ""),
        ("121", ""),
        ("123321", "132231"),
        ("1234554321", "1235445321"),
        ("23143034132", "23314041332"),
    ]

    passed = 0
    for i, (num, expected) in enumerate(test_cases, 1):
        result = solution.nextPalindrome(num)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | num={num!r} | expected={expected!r} | got={result!r}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
