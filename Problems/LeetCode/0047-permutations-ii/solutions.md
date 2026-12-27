# 47. Permutations II - Solutions

Let `n` be the length of `nums`.

## Solution 1: Backtracking with a counter

**Intuition:** think of this as a decision tree. At each level, choose any number that still has a count left, and each full path from the root to a leaf is one permutation. Track what is still available with a counter, and undo the choice when backtracking.

![Decision tree for nums = [1,2,3]](decision-tree.png)

Each node shows the permutation built so far and how many of each value (`1·2·3`) are still left. The root has every value available; each edge uses up one copy of a value; a leaf is reached when the permutation has length `n`.

Why the counter handles duplicates: the loop goes over the **distinct values** in the counter, not over the positions in `nums`. So at any level, a value like `1` is tried as one branch, no matter how many `1`s there are. Two identical copies can never start two different branches that would produce the same permutation, so no duplicates are generated and nothing needs to be filtered out afterwards.

For `nums = [1,1,2]` the counter is `{1: 2, 2: 1}`, and the tree is:

```
[]                 left 1:2, 2:1
├── [1]            left 1:1, 2:1
│   ├── [1,1]      left 1:0, 2:1  →  [1,1,2]
│   └── [1,2]      left 1:1, 2:0  →  [1,2,1]
└── [2]            left 1:2, 2:0
    └── [2,1]      left 1:1, 2:0  →  [2,1,1]
```

A position-based loop would have tried "first `1`" and "second `1`" as two separate branches at the root and produced each permutation twice.

Steps in `bt(arr)`:

1. If `len(arr) == n`, record a copy of `arr` and return.
2. For each distinct value `x` with `C[x] > 0`:
   - choose it: append `x` to `arr` and decrement `C[x]`,
   - recurse,
   - undo it: increment `C[x]` and pop from `arr`.

`arr[:]` is needed when recording, because `arr` is the same list being mutated through the whole search.

**Time complexity:** $O(n \cdot n!)$ - in the worst case (all distinct) there are $n!$ leaves, and copying each one costs $O(n)$. Duplicates only shrink the tree.

The $n!$ comes from the number of permutations without repetition, $\dfrac{n!}{(n-r)!}$ (see section 4 of [Combinations & Permutations](../../../Math/combinations-and-permutations.md)). Each permutation uses all `n` numbers, so $r = n$ and the count is $\dfrac{n!}{0!} = n!$.

**Space complexity:** $O(n)$ extra, excluding the output - the recursion depth, `arr`, and the counter are each at most `n`.

```python
from collections import Counter

class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        C = Counter(nums)
        res = []

        def bt(arr):
            if len(arr) == len(nums):
                res.append(arr[:])
                return
            for x in C:
                if C[x] > 0:
                    arr.append(x)
                    C[x] -= 1
                    bt(arr)
                    C[x] += 1
                    arr.pop()

        bt([])
        return res
```
