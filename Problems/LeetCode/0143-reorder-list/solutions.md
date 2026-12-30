# 143. Reorder List - Solutions

Let `n` be the number of nodes in the list.

## Solution 1: Split, prepare, merge

**Intuition:** the answer takes nodes from the front and the back in turn: `L0, Ln, L1, Ln-1, …`. A singly linked list can't walk backwards, but if the second half is reversed, its head *is* `Ln`. Then the task is just to weave two lists together.

This follows the same three-step template as merge sort on a linked list:

1. **Split:** cut the list in the middle into two lists.
2. **Prepare:** change the second half. Merge sort sorts each half; here we reverse it.
3. **Merge:** combine the two halves. Merge sort takes the smaller head each time; here we take one node from each list in turn.

For `head = [1,2,3,4,5]`:

```
split:    1 → 2 → 3        4 → 5
prepare:  1 → 2 → 3        5 → 4
merge:    1 → 5 → 2 → 4 → 3
```

**1. Split** (`split(head)`): a slow pointer `s` moves one step and a fast pointer `f` moves two. Starting `f` at `head.next` makes `s` stop at the **end of the first half**, so the first half gets the extra node when `n` is odd (`[1,2,3]` and `[4,5]`). `second = s.next` is the head of the second half, and `s.next = None` cuts the list in two.

**2. Prepare:** the standard reverse loop over `second`. When it finishes, `p` is the head of the reversed half (`5 → 4`).

**3. Merge:** `l1` walks the first half and `l2` walks the reversed second half. On each round:
- save `t1 = l1.next`, link `l1 → l2`, and move `l1` on to `t1`,
- save `t2 = l2.next`, link `l2 → l1` (now the next first-half node), and move `l2` on to `t2`.

The loop runs `while l2`, because the second half is never longer than the first. When `n` is odd, the first half's last node (`3`) is left at the end, and its `next` is already `None` from the split.

The early return for 0 or 1 nodes covers lists that are already in order, and it also makes sure `head.next` exists in `split`.

**Time complexity:** $O(n)$ - each step is one pass: the split walks about half the list, the reverse goes over half, and the merge visits every node once.

**Space complexity:** $O(1)$ - only a few pointers; the nodes are relinked in place.

```python
class Solution:
    def split(self, head):  # cuts the list, returns the second half
        s, f = head, head.next
        while f and f.next:
            s = s.next
            f = f.next.next
        second = s.next
        s.next = None
        return second

    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return
        # 1. split
        second = self.split(head)
        # 2. prepare: reverse the second half
        p, c = None, second
        while c:
            t = c.next
            c.next = p
            p = c
            c = t
        # 3. merge: alternate
        l1, l2 = head, p
        while l2:
            t1 = l1.next
            l1.next = l2
            l1 = t1

            t2 = l2.next
            l2.next = l1
            l2 = t2
```
