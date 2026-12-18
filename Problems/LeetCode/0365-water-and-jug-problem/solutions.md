# 365. Water and Jug Problem - Solutions

## Solution 1: BFS over jug states

A state is the pair `(a, b)`: the liters currently in the `x`-jug and the `y`-jug, with `0 <= a <= x` and `0 <= b <= y`. Start from `(0, 0)` and BFS over the six moves:

- Fill a jug: `(x, b)` or `(a, y)`.
- Empty a jug: `(0, b)` or `(a, 0)`.
- Pour `x`-jug into `y`-jug: move `t = min(a, y - b)` liters, giving `(a - t, b + t)`.
- Pour `y`-jug into `x`-jug: move `t = min(b, x - a)` liters, giving `(a + t, b - t)`.

Return `True` as soon as a state has `a + b == target`. If the queue empties first, the target is unreachable. If `target > x + y`, no state can hold that much water, so we can return `False` right away.

There are at most `(x + 1)(y + 1)` states, each with 6 moves.

**Time complexity:** $O(x \cdot y)$ - each state is visited at most once.

**Space complexity:** $O(x \cdot y)$ - for the visited set and queue.

```python
from collections import deque

class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target > x + y:
            return False
        Q = deque([(0, 0)])
        visited = {(0, 0)}
        while Q:
            a, b = Q.popleft()
            if a + b == target:
                return True
            xy = min(a, y - b)  # pour x-jug into y-jug
            yx = min(b, x - a)  # pour y-jug into x-jug
            for nxt in (
                (x, b), (a, y),
                (0, b), (a, 0),
                (a - xy, b + xy), (a + yx, b - yx),
            ):
                if nxt not in visited:
                    visited.add(nxt)
                    Q.append(nxt)
        return False
```

## Solution 2: Math (Bézout's identity)

Look at the **total** water `a + b` instead of the individual jugs. Every move changes the total by `0`, `±x` or `±y`:

- Filling or emptying a jug only matters when it is completely full or empty in the end, so it changes the total by `x` or `y`. (Filling a partly full jug or emptying a partly empty one leads to states that can also be reached in other ways, so no new totals appear.)
- Pouring between jugs leaves the total unchanged.

So every reachable total has the form `p·x + q·y` for integers `p, q`. By **Bézout's identity**, the values of `p·x + q·y` are exactly the multiples of `g = gcd(x, y)`. Every multiple of `g` from `0` up to `x + y` can actually be reached, using the same fill-pour-empty loop as in Example 1. Totals above `x + y` can never fit in the jugs.

So the answer is `True` exactly when:

```
target <= x + y  and  target % gcd(x, y) == 0
```

Check Example 2: `gcd(2, 6) = 2` and `5 % 2 != 0`, so the answer is `False`.

**Time complexity:** $O(\log \min(x, y))$ - for the gcd.

**Space complexity:** $O(1)$.

```python
from math import gcd

class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        return target <= x + y and target % gcd(x, y) == 0
```
