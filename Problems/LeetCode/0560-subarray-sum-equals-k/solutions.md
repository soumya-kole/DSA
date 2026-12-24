# 560. Subarray Sum Equals K - Solutions

Let `n` be the length of `nums`.

`nums` can contain negative numbers and zeros, so a sliding window doesn't work here: making the window longer can make its sum go down, so there is no rule for when to grow or shrink it.

## Solution 1: Prefix sum + hash map

`ps` is the sum of all elements so far. The sum of a subarray is the difference of two prefix sums:

```
sum(subarray) = current ps - earlier ps
```

If `earlier ps = ps - k`, then:

```
sum(subarray) = ps - (ps - k) = k
```

So the number of subarrays that end at the current index with sum `k` is **how many times `ps - k` has appeared as an earlier prefix sum**. Each earlier occurrence is a different starting point, so each gives a different subarray. For example, if `ps - k` was seen 3 times before, 3 subarrays end here with sum `k`, and the answer goes up by 3.

Keep a hash map `count` from each prefix sum seen so far to how many times it was seen, and walk through `nums` once:

1. Add the current number to `ps`.
2. Add `count[ps - k]` to the answer.
3. Record the current prefix sum: `count[ps] += 1`. If `ps` had been seen 3 times, it has now been seen 4 times.

Start with `count = {0: 1}`. This stands for the empty prefix before index `0`, so subarrays that start at index `0` are counted too.

The map stores **counts**, not just whether a prefix sum appeared. With zeros or negatives the same prefix sum can show up several times, and each earlier occurrence starts a different subarray.

Step 2 must come before step 3. Otherwise, when `k = 0`, the current prefix sum would match itself and count an empty subarray.

Trace for `nums = [1, -1, 0]`, `k = 0` (the answer is 3: `[1, -1]`, `[0]` and `[1, -1, 0]`):

| `i` | `nums[i]` | `ps` | `ps - k` | `count[ps - k]` | `ans` | `count` after |
|-----|-----------|------|----------|-----------------|-------|---------------|
| start | | 0 | | | 0 | `{0: 1}` |
| 0 | 1 | 1 | 1 | 0 | 0 | `{0: 1, 1: 1}` |
| 1 | -1 | 0 | 0 | 1 | 1 | `{0: 2, 1: 1}` |
| 2 | 0 | 0 | 0 | 2 | 3 | `{0: 3, 1: 1}` |

At `i = 2`, the prefix sum `0` was seen twice before (at the start and after `i = 1`), so two subarrays end here: `[1, -1, 0]` and `[0]`.

**Time complexity:** $O(n)$ - one pass with $O(1)$ hash map work per element.

**Space complexity:** $O(n)$ - the map holds at most `n + 1` distinct prefix sums.

```python
from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = defaultdict(int)
        count[0] = 1
        ps = ans = 0
        for x in nums:
            ps += x
            ans += count[ps - k]
            count[ps] += 1
        return ans
```
