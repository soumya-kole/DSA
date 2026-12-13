---
difficulty: Medium
tags:
    - Array
    - Breadth-First Search
    - Matrix
---

# [286. Walls and Gates 🔒](https://leetcode.com/problems/walls-and-gates)

## Description

You are given an `m x n` grid `rooms` initialized with these three possible values.

- `-1` A wall or an obstacle.
- `0` A gate.
- `INF` Infinity means an empty room. We use the value `2^31 - 1 = 2147483647` to represent `INF` as you may assume that the distance to a gate is less than `2147483647`.

Fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate, it should be filled with `INF`.

### Example 1:

```
Input: rooms = [[2147483647,-1,0,2147483647],[2147483647,2147483647,2147483647,-1],[2147483647,-1,2147483647,-1],[0,-1,2147483647,2147483647]]
Output: [[3,-1,0,1],[2,2,1,-1],[1,-1,2,-1],[0,-1,3,4]]
```

```mermaid
block-beta
  columns 3
  block:input
    columns 4
    i00[" "] i01[" "] i02["G"] i03[" "]
    i10[" "] i11[" "] i12[" "] i13[" "]
    i20[" "] i21[" "] i22[" "] i23[" "]
    i30["G"] i31[" "] i32[" "] i33[" "]
  end
  fill<["Distance from gates"]>(right)
  block:output
    columns 4
    o00["3"] o01[" "] o02["G"] o03["1"]
    o10["2"] o11["2"] o12["1"] o13[" "]
    o20["1"] o21[" "] o22["2"] o23[" "]
    o30["G"] o31[" "] o32["3"] o33["4"]
  end
  classDef wall fill:#444,color:#fff,stroke:#222
  classDef gate fill:#2e7d32,color:#fff,stroke:#1b5e20
  classDef room fill:#e3f2fd,color:#000,stroke:#90caf9
  class i01,i13,i21,i23,i31,o01,o13,o21,o23,o31 wall
  class i02,i30,o02,o30 gate
  class i00,i03,i10,i11,i12,i20,i22,i32,i33,o00,o03,o10,o11,o12,o20,o22,o32,o33 room
```

### Example 2:

```
Input: rooms = [[-1]]
Output: [[-1]]
```

```mermaid
block-beta
  columns 3
  block:input
    columns 1
    i00[" "]
  end
  fill<["Distance from gates"]>(right)
  block:output
    columns 1
    o00[" "]
  end
  classDef wall fill:#444,color:#fff,stroke:#222
  class i00,o00 wall
```

### Constraints:

- `m == rooms.length`
- `n == rooms[i].length`
- `1 <= m, n <= 250`
- `rooms[i][j]` is `-1`, `0`, or `2^31 - 1`.
