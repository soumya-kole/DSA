# 162. Find Peak Element - Solutions

Let `n` be the length of `nums`.

## Solution 1: Linear scan, checking both neighbors

Check each index directly against the definition of a peak. For index `i`, take its left and right neighbors, using `-∞` for a neighbor outside the array (as the problem says to imagine). If `left < nums[i] > right`, then `i` is a peak.

A peak always exists. Start at index `0` and keep stepping right while the next number is bigger. Either you stop somewhere, and the number you stopped on is bigger than both neighbors, or you reach the end, and the last number is a peak because `nums[n] = -∞`. So the loop always returns, and the final `return -1` is never reached. It is only there so the function always returns an `int`.

This doesn't meet the required $O(\log n)$, but it is the most direct way to read the problem.

**Time complexity:** $O(n)$ - one pass, with constant work per index.

**Space complexity:** $O(1)$.

```python
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        NEG_INF = -float("inf")
        for i in range(len(nums)):
            left = nums[i - 1] if i > 0 else NEG_INF
            right = nums[i + 1] if i < len(nums) - 1 else NEG_INF
            if left < nums[i] > right:
                return i
        return -1  # never reached: a peak always exists
```

## Solution 2: Binary search on the slope

The array doesn't need to be sorted for binary search to work here. This uses the standard `lo <= hi` template with `mid = (lo + hi) // 2`, and the same neighbor check as Solution 1, so `mid` is tested directly:

- If `left < nums[mid] > right`, `mid` is a peak: return it.
- Else, if `nums[mid] < right`, we are going **uphill** to the right, so a peak lies to the right of `mid`: `lo = mid + 1`.
- Otherwise `nums[mid] > right` (neighbors are never equal), and since `mid` is not a peak, `left > nums[mid]`. We are going **uphill** to the left, so a peak lies to the left of `mid`: `hi = mid - 1`.

Both moves skip `mid`, which is safe because `mid` was just checked and is not a peak.

**Why a peak stays inside `[lo, hi]`.** The search keeps two facts true:

- Just left of `lo` is smaller: `nums[lo - 1] < nums[lo]` (or `lo = 0`, where the left side is `-∞`).
- Just right of `hi` is smaller: `nums[hi + 1] < nums[hi]` (or `hi = n - 1`, where the right side is `-∞`).

Both hold at the start. `lo = mid + 1` only happens when `nums[mid] < nums[mid + 1]`, so the first fact still holds for the new `lo`. `hi = mid - 1` only happens when `nums[mid - 1] > nums[mid]`, so the second still holds for the new `hi`. With both edges of `[lo, hi]` going downhill to the outside, the largest element in `[lo, hi]` is a peak. So the range always contains a peak, the loop always returns one, and the final `return -1` is never reached.

Trace for `nums = [1, 2, 1, 3, 5, 6, 4]` (goes right):

| `lo` | `hi` | `mid` | `left`, `nums[mid]`, `right` | move |
|------|------|-------|------------------------------|------|
| 0 | 6 | 3 | 1, 3, 5 - uphill to the right | `lo = 4` |
| 4 | 6 | 5 | 5, 6, 4 - peak | return `5` |

Trace for `nums = [6, 5, 4, 3, 2, 1]` (goes left):

| `lo` | `hi` | `mid` | `left`, `nums[mid]`, `right` | move |
|------|------|-------|------------------------------|------|
| 0 | 5 | 2 | 5, 4, 3 - uphill to the left | `hi = 1` |
| 0 | 1 | 0 | -∞, 6, 5 - peak | return `0` |

**Time complexity:** $O(\log n)$ - the range halves each step.

**Space complexity:** $O(1)$.

```python
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        NEG_INF = -float("inf")
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            left = nums[mid - 1] if mid > 0 else NEG_INF
            right = nums[mid + 1] if mid < len(nums) - 1 else NEG_INF
            if left < nums[mid] > right:
                return mid
            if nums[mid] < right:  # uphill to the right, a peak is to the right
                lo = mid + 1
            else:  # uphill to the left, a peak is to the left
                hi = mid - 1
        return -1  # never reached: a peak always exists in [lo, hi]
```
