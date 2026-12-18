class Solution:
    def reverseParentheses(self, s: str) -> str:
        pass


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("(abcd)", "dcba"),
        ("(u(love)i)", "iloveu"),
        ("(ed(et(oc))el)", "leetcode"),
        ("abc", "abc"),
        ("a(bcdefghijkl(mno)p)q", "apmnolkjihgfedcbq"),
        ("()", ""),
        ("ta()usw((((a))))", "tauswa"),
        ("((ab))", "ab"),
        ("(ab)(cd)", "badc"),
        ("x(ab(cd)ef)y", "xfecdbay"),
    ]

    passed = 0
    for i, (s, expected) in enumerate(test_cases, 1):
        result = solution.reverseParentheses(s)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | s={s!r} | expected={expected!r} | got={result!r}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
