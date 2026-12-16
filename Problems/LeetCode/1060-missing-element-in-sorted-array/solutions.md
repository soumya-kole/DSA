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

Since `missing(i)` is non-decreasing, binary search for the last index `i` with `missing(i) < k`. Index `0` always qualifies (`missing(0) = 0 < k`), so the search space is `[0, n - 1]` and the answer always exists. Then return `nums[0] + i + k`.

The search below keeps the invariant `missing(lo) < k`, and uses `mid = (lo + hi + 1) // 2` (rounding up) so that `lo = mid` always makes progress.

**Time complexity:** $O(\log n)$ - a single binary search.

**Space complexity:** $O(1)$.

```python
class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        def missing(i: int) -> int:
            return nums[i] - nums[0] - i

        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if missing(mid) < k:
                lo = mid
            else:
                hi = mid - 1
        return nums[0] + lo + k
```
