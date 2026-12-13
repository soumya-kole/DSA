# 286. Walls and Gates - Solutions

## Solution 1: Multi-source BFS

Let `R` and `C` be the number of rows and columns, and `W`, `E`, `G` the wall (`-1`), empty-room (`2^31 - 1`) and gate (`0`) values.

Instead of running a BFS from every empty room to find its nearest gate, run a single BFS outward from all gates at once. Seed a queue with every gate's coordinates, then expand level by level: each step from the queue reaches cells exactly one step farther from the nearest gate than the cells that enqueued them. Skip walls and cells already visited (i.e. not still empty, `E`). Since the BFS expands uniformly from all gates simultaneously, the first time a room is reached is guaranteed to be via its nearest gate.

**Time complexity:** $O(RC)$ - each cell is enqueued and processed at most once.

**Space complexity:** $O(RC)$ - for the BFS queue in the worst case (e.g. all gates, no walls).

```python
from collections import deque

class Solution:
    def wallsAndGates(self, rooms: List[List[int]]) -> None:
        W, E, G = -1, 2**31 - 1, 0
        R, C = len(rooms), len(rooms[0])
        DQ = deque(
            (r, c) for r in range(R) for c in range(C) if rooms[r][c] == G
        )
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while DQ:
            r, c = DQ.popleft()
            for ri, ci in directions:
                nr, nc = r + ri, c + ci
                if 0 <= nr < R and 0 <= nc < C and rooms[nr][nc] == E:
                    rooms[nr][nc] = rooms[r][c] + 1
                    DQ.append((nr, nc))
```
