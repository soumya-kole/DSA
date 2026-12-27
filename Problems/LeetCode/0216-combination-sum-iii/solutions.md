# 216. Combination Sum III - Solutions

## Solution 1: Backtracking over a Fixed Digit Range

Unlike [39. Combination Sum](../0039-combination-sum/solutions.md) and [40. Combination Sum II](../0040-combination-sum-ii/solutions.md), there's no input array to sort — the candidates are always the digits `1` through `9`, already in order, so the recursion walks `range(start, 10)` directly.

Backtrack with a `start` digit and the remaining sum `rem`, same as before: recursing with `x + 1` ensures each digit is used at most once and digits are only ever picked in increasing order, which also rules out duplicate combinations without any extra skip-logic (there are no duplicate values to begin with). The one addition is the digit count `k`, which shows up in two places:

- **Base case:** `len(path) == k and rem == 0`. A combination is only valid when it has *exactly* `k` digits *and* hits the target. Reaching `rem == 0` with too few digits is not an answer, and the loop simply finds nothing more to add, since every next digit `x > 0 = rem`.
- **Pruning:** the loop breaks if `x > rem` (this digit and every later one overshoot the sum) or if `len(path) >= k` (the path is already full, so adding another digit can only make it too long). Use `>=`, not `>`: with `>`, a full path that misses the target would still add a `(k+1)`-th digit and make one useless call before stopping.

**Time complexity:** $O(1)$ - the choices are just the digits `1` to `9`, and each one is either in the combination or not. So there are at most $2^9 = 512$ paths to explore, no matter how large `n` is, and copying a valid answer takes at most 9 steps. In general, if the digits were `1` to `m`, the worst case would be $O(k \cdot 2^m)$.

**Space complexity:** $O(k)$ for the recursion depth and `path`, excluding the output itself.

```python
class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        ans, path = [], []

        def bt(start, rem):
            if len(path) == k and rem == 0:
                ans.append(path[:])
                return
            for x in range(start, 10):
                if x > rem or len(path) >= k:
                    break                         # later x are too big as well, or path is already full
                path.append(x)
                bt(x + 1, rem - x)
                path.pop()

        bt(1, n)
        return ans
```
