# 1099. Two Sum Less Than K - Solutions

Let `n` be the length of `nums`.

## Solution 1: Brute force

Try every pair `i < j`. Keep the largest sum that is still below `k`. Start the answer at `-1`, so it stays `-1` if no pair qualifies.

**Time complexity:** $O(n^2)$ - every pair is checked once.

**Space complexity:** $O(1)$.

```python
class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        ans = -1
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                s = nums[i] + nums[j]
                if s < k:
                    ans = max(ans, s)
        return ans
```

## Solution 2: Sort + two pointers

Only the values matter, not their positions: any two different indices form a valid pair. So sort `nums`, then put one pointer `lo` at the smallest value and `hi` at the largest.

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

## Solution 3: Sort + binary search

Sort `nums`. For each `i`, the best partner is the largest `nums[j]` with `j > i` and `nums[i] + nums[j] < k`, that is, `nums[j] < k - nums[i]`. Because the array is sorted, binary search can find it.

Search `[i + 1, n - 1]` with `target = k - nums[i]`:

- If `nums[mid] < target`, `nums[mid]` works as a partner, and a larger one may be further right: `lo = mid + 1`.
- Otherwise `nums[mid]` is too big, and so is everything after it: `hi = mid - 1`.

When the loop ends, `hi` is the last index with `nums[hi] < target`. If `hi > i`, there is a partner, and `nums[i] + nums[hi]` is a candidate. If `hi == i`, even the smallest remaining number is too big for `nums[i]`.

Trace for `i = 3` in the sorted example (`nums[3] = 24`, `target = 60 - 24 = 36`, search `[4, 7]`):

| `lo` | `hi` | `mid` | `nums[mid]` vs 36 | move |
|------|------|-------|-------------------|------|
| 4 | 7 | 5 | 34 < 36 | `lo = 6` |
| 6 | 7 | 6 | 54 >= 36 | `hi = 5` |

The loop ends with `hi = 5`, so the best partner for `24` is `nums[5] = 34`, giving `58`.

**Time complexity:** $O(n \log n)$ - sorting, plus one $O(\log n)$ search for each of the `n` numbers.

**Space complexity:** $O(n)$ - for sorting.

```python
class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        ans = -1
        for i in range(n):
            target = k - nums[i]
            lo, hi = i + 1, n - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                if nums[mid] < target:  # nums[mid] fits, look for a bigger one
                    lo = mid + 1
                else:  # too big, go left
                    hi = mid - 1
            if hi > i:
                ans = max(ans, nums[i] + nums[hi])
        return ans
```
