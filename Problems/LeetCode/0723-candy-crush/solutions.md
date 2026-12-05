# 723. Candy Crush - Solutions

## Solution 1: Simulate mark-and-crush rounds

Repeatedly simulate one round of the game until a round crushes nothing:

1. **Mark.** Scan every horizontal triple and vertical triple of cells. Compare magnitudes with `abs()` rather than raw values so that a cell already marked in one direction (see below) doesn't break detection in the other direction. Collect every matched coordinate into a `crushed` set (a set naturally dedupes cells that belong to more than one run, e.g. the center of a plus-shaped match).
2. **Crush.** Zero out every cell in `crushed`. This must happen only after *all* marking is done for the round, since crushing early would corrupt the matches still being scanned.
3. **Drop.** For each column independently, compact the non-zero values downward in their existing relative order (like gravity), and fill the vacated cells at the top with `0`.

Repeat steps 1-3 until a pass finds no matches, then return the board.

**Time complexity:** $O(R^2 C^2)$ - each of the $O(RC)$ possible rounds does an $O(RC)$ scan-and-drop pass in the worst case.

**Space complexity:** $O(RC)$ - for the `crushed` set in the worst case.

```python
class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        rows, cols = len(board), len(board[0])

        while True:
            crushed = set()

            for r in range(rows):
                for c in range(cols - 2):
                    v = abs(board[r][c])
                    if v and v == abs(board[r][c + 1]) == abs(board[r][c + 2]):
                        crushed.update({(r, c), (r, c + 1), (r, c + 2)})

            for r in range(rows - 2):
                for c in range(cols):
                    v = abs(board[r][c])
                    if v and v == abs(board[r + 1][c]) == abs(board[r + 2][c]):
                        crushed.update({(r, c), (r + 1, c), (r + 2, c)})

            if not crushed:
                break

            for r, c in crushed:
                board[r][c] = 0

            for c in range(cols):
                insert_row = rows - 1
                for r in range(rows - 1, -1, -1):
                    if board[r][c] != 0:
                        board[insert_row][c] = board[r][c]
                        insert_row -= 1
                for r in range(insert_row, -1, -1):
                    board[r][c] = 0

        return board
```

## Solution 2: Mark in place by negating values

Same mark-crush-drop loop, but instead of collecting matched coordinates in a separate `crushed` set, mark a matched cell in place by negating its value (`-abs(board[r][c])`). Comparing with `abs()` lets a cell already negated by a horizontal match still be recognized by the vertical scan (and vice versa), so both scans can run independently without needing to know about each other's marks. Once both scans finish, any cell with a negative value was part of some run and gets crushed to `0`; the gravity step then only needs to check `> 0` to decide what survives.

This avoids the extra `crushed` set, trading it for reusing the board's own cells as the "marked" signal.

**Time complexity:** $O(R^2 C^2)$ - same as Solution 1, each of the $O(RC)$ possible rounds does an $O(RC)$ scan-and-drop pass in the worst case.

**Space complexity:** $O(1)$ - matches are marked in place on the board instead of in an auxiliary set.

```python
class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        rows, cols = len(board), len(board[0])

        while True:
            crushed = False

            # Mark horizontal runs
            for r in range(rows):
                for c in range(cols - 2):
                    if abs(board[r][c]) == abs(board[r][c + 1]) == abs(board[r][c + 2]) != 0:
                        board[r][c] = board[r][c + 1] = board[r][c + 2] = -abs(board[r][c])
                        crushed = True

            # Mark vertical runs
            for r in range(rows - 2):
                for c in range(cols):
                    if abs(board[r][c]) == abs(board[r + 1][c]) == abs(board[r + 2][c]) != 0:
                        board[r][c] = board[r + 1][c] = board[r + 2][c] = -abs(board[r][c])
                        crushed = True

            if not crushed:
                break

            # Gravity: keep positives, drop negatives (crushed) and zeros
            for c in range(cols):
                insert_row = rows - 1
                for r in range(rows - 1, -1, -1):
                    if board[r][c] > 0:
                        board[insert_row][c] = board[r][c]
                        insert_row -= 1
                for r in range(insert_row, -1, -1):
                    board[r][c] = 0

        return board
```
