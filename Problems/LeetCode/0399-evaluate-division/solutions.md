# 399. Evaluate Division - Solutions

## Solution 1: Weighted graph + BFS

Let `E` be the number of equations, `Q` the number of queries, and `V` the number of distinct variables (`V <= 2E`).

Model each variable as a node in a weighted directed graph, stored as a dict of dicts where `adj[a][b]` is the value of `a / b`. An equation `a / b = k` gives two edges: `adj[a][b] = k` and `adj[b][a] = 1 / k`. The value of `x / y` is then the product of the edge weights along any path from `x` to `y`, since the intermediate variables cancel out (`a/c = a/b * b/c`). Because the input has no contradictions, every path between the same two nodes gives the same product, so any path will do.

For each query `(s, e)`:

- If either variable never appeared in an equation, the answer is `-1.0` (this also covers `x / x` for an unknown `x`).
- If `s == e`, the answer is `1.0`.
- Otherwise, BFS from `s`, carrying the running product with each queued node, and return the product as soon as `e` is reached. If the queue empties first, `e` is in a different connected component and the answer is `-1.0`.

Mark nodes visited when they are enqueued, not when they are dequeued; otherwise the same node can be enqueued many times before it is first popped.

**Time complexity:** $O(E + Q \cdot (V + E))$ - building the graph is $O(E)$, and each query may traverse the whole graph.

**Space complexity:** $O(V + E)$ - for the adjacency map, plus the queue and visited set per query.

```python
from collections import defaultdict, deque

class Solution:
    def calcEquation(
        self, equations: List[List[str]], values: List[float], queries: List[List[str]]
    ) -> List[float]:
        adj = defaultdict(dict)
        for (x, y), v in zip(equations, values):
            adj[x][y] = v
            adj[y][x] = 1 / v

        def bfs(s: str, e: str) -> float:
            if s not in adj or e not in adj:
                return -1.0
            if s == e:
                return 1.0
            Q = deque([(s, 1.0)])
            visited = {s}
            while Q:
                n, p = Q.popleft()
                for nxt, w in adj[n].items():
                    if nxt == e:
                        return p * w
                    if nxt not in visited:
                        visited.add(nxt)
                        Q.append((nxt, p * w))
            return -1.0

        return [bfs(a, b) for a, b in queries]
```
