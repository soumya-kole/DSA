# 348. Design Tic-Tac-Toe - Solutions

## Solution 1: Store the Board, Check Only the Lines Through the Move

A move at `(row, col)` can only complete lines that pass through that cell: its row, its column, and — if the cell lies on them — the main diagonal (`row == col`) and the anti-diagonal (`row + col == n - 1`). So instead of scanning the whole board (the naive $O(n^2)$), store the board and after each move check just those (at most four) lines for `n` marks of `player`.

**Time complexity:**

- `__init__`: $O(n^2)$ to allocate the board.
- `move`: $O(n)$ — at most four lines of length $n$ are scanned.

**Space complexity:** $O(n^2)$ for the board.

```python
class TicTacToe:

    def __init__(self, n: int):
        self.n = n
        self.board = [[0] * n for _ in range(n)]

    def move(self, row: int, col: int, player: int) -> int:
        n, b = self.n, self.board
        b[row][col] = player
        if all(b[row][c] == player for c in range(n)):
            return player
        if all(b[r][col] == player for r in range(n)):
            return player
        if row == col and all(b[k][k] == player for k in range(n)):
            return player
        if row + col == n - 1 and all(b[k][n - 1 - k] == player for k in range(n)):
            return player
        return 0
```

## Solution 2: Signed Line Counters (Follow-up, $O(1)$ per move)

We never need the board itself — only, for each line, whether all `n` cells belong to one player. Since moves are always valid (no cell is played twice), keep one signed counter per line:

- `rows[i]`, `cols[j]` for each row and column, plus `diag` and `anti` for the two diagonals.
- Player 1 adds `+1`, player 2 adds `-1` to every line the move lies on.

A line's counter reaches `+n` only if all `n` cells are player 1's, and `-n` only if all are player 2's — any mix of marks pulls it strictly between. So after a move, the player wins iff `abs(counter) == n` for one of the (at most four) lines just updated. Only those lines can have changed, so nothing else needs checking.

**Time complexity:**

- `__init__`: $O(n)$ to allocate the row and column counters.
- `move`: $O(1)$ — at most four counter updates and four comparisons.

**Space complexity:** $O(n)$ — `2n + 2` counters, independent of how many moves are made.

```python
class TicTacToe:

    def __init__(self, n: int):
        self.n = n
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.anti = 0

    def move(self, row: int, col: int, player: int) -> int:
        d = 1 if player == 1 else -1
        n = self.n
        self.rows[row] += d
        self.cols[col] += d
        if row == col:
            self.diag += d
        if row + col == n - 1:
            self.anti += d
        if n in (abs(self.rows[row]), abs(self.cols[col]), abs(self.diag), abs(self.anti)):
            return player
        return 0
```
