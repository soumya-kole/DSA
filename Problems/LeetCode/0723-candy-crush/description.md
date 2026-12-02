---
difficulty: Medium
tags:
    - Array
    - Matrix
    - Simulation
---

# [723. Candy Crush 🔒](https://leetcode.com/problems/candy-crush)

## Description

This game board consists of `r` rows and `c` columns. The board holds a value for each cell. Initially, each cell contains a digit, representing the color of the candy in that cell.

Each turn attempts to crush the candies. A candy crush happens if three or more candies with the same color are matched in a group of three or more adjacent candies in a vertical or horizontal line. Different colors in the same group are not allowed.

After crushing all the candies simultaneously, each empty cell retains the color of nothing (`0`) while the candies above it fall down vertically to fill the empty cells, leaving behind more empty cells at the top if necessary. No new candies will drop outside the top boundary.

After the above steps are performed, if any more candies can be crushed, repeat the above step. If there are no more candies that can be crushed, return the current board.

You need to perform the above operation until there are no more candies to crush.

### Example 1:

```
Input: board = [[110,5,112,113,114],[210,211,5,213,214],[310,311,3,313,314],[410,411,412,5,414],[5,1,512,3,3],[610,4,1,613,614],[710,1,2,713,714],[810,1,2,1,1],[1,1,2,2,2],[4,1,4,4,1014]]
Output: [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[110,0,0,0,114],[210,0,0,0,214],[310,0,0,113,314],[410,0,0,213,414],[610,211,112,313,614],[710,311,412,613,714],[810,411,512,713,1014]]
```

### Example 2:

```
Input: board = [[1,3,5,5,2],[3,4,3,3,1],[3,2,4,5,2],[2,4,4,5,5],[1,4,4,1,1]]
Output: [[1,3,0,0,0],[3,4,0,5,2],[3,2,0,3,1],[2,4,0,5,2],[1,4,3,1,1]]
```

### Constraints:

- `m == board.length`
- `n == board[i].length`
- `3 <= m, n <= 50`
- `1 <= board[i][j] <= 2000`
