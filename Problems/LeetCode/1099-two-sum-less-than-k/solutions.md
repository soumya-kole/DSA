# 1099. Two Sum Less Than K - Solutions

Let `n` be the length of `nums`.

## Solution 1: Sort + two pointers

Only the values matter, not their positions: any two different indices form a valid pair. So sort `nums`, then put one pointer `lo` at the smallest value and `hi` at the largest. Start the answer at `-1`, so it stays `-1` if no pair qualifies.

- If `nums[lo] + nums[hi] < k`, this sum is a candidate. It is also the best sum `nums[lo]` can make, because `nums[hi]` is the largest partner still available. Record it and move `lo` right to try a bigger small number.
- Otherwise the sum is too big. `nums[hi]` can't pair with `nums[lo]`, and every other remaining number is at least `nums[lo]`, so `nums[hi]` can't pair with anything. Move `hi` left.

Stop when the pointers meet.

Trace for `nums = [34, 23, 1, 24, 75, 33, 54, 8]`, `k = 60` (sorted: `[1, 8, 23, 24, 33, 34, 54, 75]`):

| `lo` | `hi` | sum | move | `ans` |
|------|------|-----|------|-------|
| 0 | 7 | 1 + 75 = 76 | too big, `hi = 6` | -1 |
| 0 | 6 | 1 + 54 = 55 | record, `lo = 1` | 55 |
| 1 | 6 | 8 + 54 = 62 | too big, `hi = 5` | 55 |
| 1 | 5 | 8 + 34 = 42 | record, `lo = 2` | 55 |
| 2 | 5 | 23 + 34 = 57 | record, `lo = 3` | 57 |
| 3 | 5 | 24 + 34 = 58 | record, `lo = 4` | 58 |
| 4 | 5 | 33 + 34 = 67 | too big, `hi = 4` | 58 |

The pointers meet, and the answer is `58`.

**Time complexity:** $O(n \log n)$ - for sorting; the two-pointer pass is $O(n)$.

**Space complexity:** $O(n)$ - Python's sort may use up to $O(n)$ extra space.

```python
class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans = -1
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            s = nums[lo] + nums[hi]
            if s < k:
                ans = max(ans, s)
                lo += 1
            else:
                hi -= 1
        return ans
```
