# 1842. Next Palindrome Using Same Digits - Solutions

## Solution 1: Next Permutation on the Left Half

A palindrome is fully determined by its left half (plus the middle digit when the length is odd). Any rearrangement of the digits that is still a palindrome must keep the same multiset of digits in its left half, and the middle digit is forced: it is the only digit with an odd count. So the palindromes we can build correspond one-to-one with the permutations of the left half, and they are ordered the same way, because a bigger left half means a bigger number.

That turns the problem into "find the next permutation of the left half":

1. Take `half = num[:n // 2]`.
2. Scan from the right for the first index `i` with `half[i] < half[i + 1]`. If none exists, the half is already in descending order, which is its largest permutation, so return `""`.
3. Scan from the right for the first index `j` with `half[j] > half[i]`, and swap `half[i]` and `half[j]`.
4. Reverse `half[i + 1:]` so the suffix is as small as possible.
5. Mirror it: `half + middle + reversed(half)`.

**Time complexity:** $O(n)$ - next permutation is linear in the half length, and building the answer is linear.

**Space complexity:** $O(n)$ - for the list holding the half and the output string.

```python
class Solution:
    def nextPalindrome(self, num: str) -> str:
        n = len(num)
        half = list(num[: n // 2])

        i = len(half) - 2
        while i >= 0 and half[i] >= half[i + 1]:
            i -= 1
        if i < 0:
            return ""

        j = len(half) - 1
        while half[j] <= half[i]:
            j -= 1
        half[i], half[j] = half[j], half[i]
        half[i + 1 :] = reversed(half[i + 1 :])

        left = "".join(half)
        return left + num[n // 2 : n - n // 2] + left[::-1]
```

## Solution 2: Brute Force over Half Permutations

Same observation, but instead of computing the next permutation directly, try every distinct permutation of the left half and keep the smallest one that is greater than the current half. This is only practical for tiny inputs, but it is a handy way to check Solution 1.

**Time complexity:** $O(m! \cdot m)$ - where $m = n / 2$; every permutation is generated and compared.

**Space complexity:** $O(m! \cdot m)$ - the set of distinct permutations.

```python
from itertools import permutations


class Solution:
    def nextPalindrome(self, num: str) -> str:
        n = len(num)
        half = num[: n // 2]
        bigger = [p for p in {"".join(p) for p in permutations(half)} if p > half]
        if not bigger:
            return ""
        left = min(bigger)
        return left + num[n // 2 : n - n // 2] + left[::-1]
```
