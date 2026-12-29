# 2. Median Finder - Solutions

Let `n` be the number of values added so far.

## Solution 1: Two heaps

**Intuition:** the median only depends on the middle of the sorted list. So split the numbers into a smaller half and a larger half, and keep just the two edges of the middle handy: the largest value of the smaller half and the smallest value of the larger half.

- `max_heap` holds the **smaller half**. It is a max heap, so its top is the largest of the small values. Python's `heapq` only has a min heap, so values are stored negated: the top is `-max_heap[0]`.
- `min_heap` holds the **larger half**. Its top, `min_heap[0]`, is the smallest of the large values.

Two rules are kept after every `add_number`:

1. Every value in `max_heap` is `<=` every value in `min_heap`.
2. The sizes are equal, or `max_heap` has exactly one more value.

`add_number(num)`:

1. If `max_heap` is empty or `num <= -max_heap[0]`, `num` belongs in the smaller half: push it onto `max_heap`. Otherwise push it onto `min_heap`. This keeps rule 1.
2. Rebalance to keep rule 2. If `max_heap` has two more values than `min_heap`, move its top across to `min_heap`. If `min_heap` has more values than `max_heap`, move its top across to `max_heap`. Moving a top keeps rule 1, since it is the value closest to the other half.

`find_median()`:

- Equal sizes (even count): the two middle values are the two tops, so return their mean.
- Otherwise (odd count): `max_heap` has the extra value, and its top is the middle value.

Trace for adding `5, 1, 9, 7`, showing the lists exactly as stored. `max_heap` holds negated values, so its top `max_heap[0]` is the most negative value, and `-max_heap[0]` is the largest of the smaller half:

| add | push to | before rebalance: `max_heap`, `min_heap` | after rebalance: `max_heap`, `min_heap` | median |
|-----|---------|------------------------------------------|-----------------------------------------|--------|
| 5 | `max_heap` (empty) | `[-5]`, `[]` | `[-5]`, `[]` | `-(-5)` = 5 |
| 1 | `max_heap` (1 <= 5) | `[-5, -1]`, `[]` | `[-1]`, `[5]` | `(-(-1) + 5) / 2` = 3.0 |
| 9 | `min_heap` (9 > 1) | `[-1]`, `[5, 9]` | `[-5, -1]`, `[9]` | `-(-5)` = 5 |
| 7 | `min_heap` (7 > 5) | `[-5, -1]`, `[7, 9]` | `[-5, -1]`, `[7, 9]` | `(-(-5) + 7) / 2` = 6.0 |

When a value moves between the heaps it flips sign: adding `1` makes `max_heap` too big, so its top `-5` is popped and pushed onto `min_heap` as `5`.

**Time complexity:** $O(\log n)$ for `add_number` - it does at most a few heap pushes and pops, each taking $O(\log n)$. $O(1)$ for `find_median`, which only looks at the two tops.

**Space complexity:** $O(n)$ - every value added is stored in one of the two heaps.

```python
import heapq

class MedianFinder:
    def __init__(self):
        self.max_heap = []  # smaller half, stored negated
        self.min_heap = []  # larger half

    def add_number(self, num: int) -> None:
        if not self.max_heap or -self.max_heap[0] >= num:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)

        if len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        elif len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    def find_median(self) -> float:
        if len(self.max_heap) == len(self.min_heap):
            return (-self.max_heap[0] + self.min_heap[0]) / 2.0
        return -self.max_heap[0]
```
