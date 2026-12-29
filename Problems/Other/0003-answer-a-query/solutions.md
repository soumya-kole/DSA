# 3. Answer a Query - Solutions

Let `Q` be the number of queries.

`N` can be as large as $10^9$, so the boolean array must **not** be built: `[False] * N` would need gigabytes of memory. Only the indices that were SET matter, and there are at most `Q` of them. Store just those.

## Solution 1: Min heap

**Intuition:** keep every SET index in a min heap. For `GET i`, the answer is the smallest stored index that is `>= i`. Pop the indices smaller than `i` off the top until the top is `>= i`; that top is the answer. Then push the popped indices back, because later GETs with smaller `i` may still need them.

1. `SET i`: push `i` onto the heap.
2. `GET i`:
   - pop indices while the top is `< i`, saving them in `temp`,
   - the answer is the top of the heap, or `-1` if the heap is now empty,
   - push everything in `temp` back.

Trace for Example 1, `queries = [[2,3],[1,2],[2,1],[2,3],[2,2]]`:

| query | heap before | popped | answer | heap after |
|-------|-------------|--------|--------|------------|
| GET 3 | `[]` | | -1 | `[]` |
| SET 2 | `[]` | | | `[2]` |
| GET 1 | `[2]` | | 2 | `[2]` |
| GET 3 | `[2]` | `2` | -1 | `[2]` |
| GET 2 | `[2]` | | 2 | `[2]` |

**Time complexity:** $O(Q^2 \log Q)$ in the worst case - a SET costs $O(\log Q)$, but a GET may pop and push back every stored index smaller than `i`, which is up to `Q` heap operations. This is too slow when many GETs ask about large indices.

**Space complexity:** $O(Q)$ - the heap and `temp` each hold at most `Q` indices.

```python
import heapq

class Solution:
    def answerQueries(self, queries: List[List[int]], N: int) -> List[int]:
        H, output = [], []
        for qt, i in queries:
            if qt == 1:
                heapq.heappush(H, i)
            else:
                temp = []
                while H and H[0] < i:
                    temp.append(heapq.heappop(H))
                output.append(H[0] if H else -1)
                for t in temp:
                    heapq.heappush(H, t)
        return output
```

## Solution 2: Sorted list + binary search

**Intuition:** a heap only gives fast access to the smallest value, but GET asks for the smallest value `>= i`. Keep the SET indices in a **sorted list** instead, and binary search finds that value straight away.

`bisect_left(s, i)` returns the first position `j` where `s[j] >= i`:

1. `SET i`: find `j`, and insert `i` there unless it is already stored. This keeps `s` sorted with no duplicates.
2. `GET i`: find `j`. If `j < len(s)`, the answer is `s[j]`; otherwise no stored index is `>= i`, so the answer is `-1`.

**Time complexity:** each GET is $O(\log Q)$ (a binary search). Each SET is a binary search plus a list insert, and the insert may shift up to `Q` elements, so it is $O(Q)$ in the worst case and $O(Q^2)$ overall. In practice the shift is one fast memory move, so this is much faster than Solution 1. For a guaranteed $O(\log Q)$ SET, use a balanced BST or `sortedcontainers.SortedList` instead of a plain list.

**Space complexity:** $O(Q)$ - one entry per distinct SET index.

```python
from bisect import bisect_left

class Solution:
    def answerQueries(self, queries: List[List[int]], N: int) -> List[int]:
        s, output = [], []
        for qt, i in queries:
            j = bisect_left(s, i)
            if qt == 1:
                if j == len(s) or s[j] != i:
                    s.insert(j, i)
            else:
                output.append(s[j] if j < len(s) else -1)
        return output
```
