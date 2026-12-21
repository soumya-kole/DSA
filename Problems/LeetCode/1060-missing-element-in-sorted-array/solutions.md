# 1060. Missing Element in Sorted Array - Solutions

Let `n` be the length of `nums`.

The key quantity is the number of missing values between `nums[0]` and `nums[i]`:

```
missing(i) = nums[i] - nums[0] - i
```

The span `nums[0]..nums[i]` contains `nums[i] - nums[0] + 1` integers, of which `i + 1` are present in the array, so the rest are missing. Because the elements are sorted and unique, `missing(i)` is non-decreasing in `i`.

Once we know the last index `i` with `missing(i) < k`, the answer lies after `nums[i]` (and before `nums[i + 1]`, if it exists). We still need `k - missing(i)` more missing numbers after `nums[i]`, and there are no array elements in the way, so the answer is:

```
nums[i] + (k - missing(i)) = nums[0] + i + k
```

## Solution 1: Linear scan

Walk through adjacent pairs. The gap between `nums[i - 1]` and `nums[i]` holds `nums[i] - nums[i - 1] - 1` missing numbers. If `k` fits inside the gap, the answer is `nums[i - 1] + k`; otherwise subtract the gap from `k` and move on. If we run off the end of the array, the answer is `nums[-1] + k`.

**Time complexity:** $O(n)$ - one pass over the array.

**Space complexity:** $O(1)$.

```python
class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        for i in range(1, len(nums)):
            gap = nums[i] - nums[i - 1] - 1
            if k <= gap:
                return nums[i - 1] + k
            k -= gap
        return nums[-1] + k
```

## Solution 2: Binary search

Since `missing(i)` is non-decreasing, binary search for the last index `i` with `missing(i) < k`. Index `0` always qualifies (`missing(0) = 0 < k`), so the search space is `[0, n - 1]` and the answer always exists.

This uses the standard `lo <= hi` template with `mid = (lo + hi) // 2`:

- If `missing(mid) < k`, there are not enough missing numbers up to `nums[mid]` yet, so the answer is to the right of `nums[mid]`: `lo = mid + 1`.
- Otherwise, there are already at least `k` missing numbers before `nums[mid]`, so the answer is to its left: `hi = mid - 1`.

When the loop ends, `lo = hi + 1`. Every index `<= hi` has `missing < k`, and every index `>= lo` has `missing >= k`. So `hi` is exactly the last index with `missing(hi) < k`. `hi` never drops below `0`, because index `0` always moves `lo` right, never `hi` left.

Up to `nums[hi]`, we have already passed `missing(hi)` missing numbers, which is fewer than `k`. So we still need `k - missing(hi)` more, and none of them is blocked by an array element (the next element, if any, has `missing >= k`). So the answer is:

```
nums[hi] + (k - missing(hi))
```

Trace for `nums = [4, 7, 9, 10]`, `k = 3` (`missing` = `[0, 2, 3, 3]`):

| `lo` | `hi` | `mid` | `missing(mid)` | move |
|------|------|-------|----------------|------|
| 0 | 3 | 1 | 2 < 3 | `lo = 2` |
| 2 | 3 | 2 | 3 >= 3 | `hi = 1` |

The loop ends with `hi = 1`. Up to `nums[1] = 7` we have passed `missing(1) = 2` missing numbers (5 and 6), so we still need `3 - 2 = 1` more: the answer is `7 + 1 = 8`.

**Time complexity:** $O(\log n)$ - a single binary search.

**Space complexity:** $O(1)$.

```python
class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        def missing(i: int) -> int:
            return nums[i] - nums[0] - i

        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if missing(mid) < k:  # not enough missing up to mid, go right
                lo = mid + 1
            else:  # at least k missing before nums[mid], go left
                hi = mid - 1
        return nums[hi] + (k - missing(hi))
```
