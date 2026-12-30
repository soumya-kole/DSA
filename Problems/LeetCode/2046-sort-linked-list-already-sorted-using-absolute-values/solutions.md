# 2046. Sort Linked List Already Sorted Using Absolute Values - Solutions

Let `n` be the number of nodes in the list.

**Key observation:** the list is sorted by absolute value, so:

- the non-negative values are already in increasing order,
- the negative values are in **decreasing** order of actual value. Bigger absolute value means more negative: `-5` comes before `-10`.

So no real sorting is needed. The negatives are just in reverse order and in the wrong place.

For `head = [0,2,-5,5,10,-10]`, the negatives are `-5, -10` and should end up as `-10, -5` at the front.

## Solution 1: Move each negative to the front

**Intuition:** walk the list. Whenever a node is negative, unlink it and put it at the head. Each negative we meet is smaller than every negative before it, so putting it at the front keeps the front part in increasing order. The non-negatives never move.

Steps, with `prev` and `cur` starting at `head` and `head.next`:

1. If `cur.val < 0`:
   - unlink it: `prev.next = cur.next`,
   - put it in front: `cur.next = head`, `head = cur`,
   - continue from `prev.next`. `prev` stays put, because its next node is new.
2. Otherwise move both pointers on.

We start from `head.next` because the head is already at the front: even if it's negative, nothing can go before it yet.

```
[0, 2, -5, 5, 10, -10]
-5 to front   →  [-5, 0, 2, 5, 10, -10]
-10 to front  →  [-10, -5, 0, 2, 5, 10]
```

**Time complexity:** $O(n)$ - one pass, and moving a node to the front is a constant number of pointer changes.

**Space complexity:** $O(1)$ - only `prev`, `cur` and `head` are used; the nodes are relinked in place.

```python
class Solution:
    def sortLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, cur = head, head.next
        while cur:
            if cur.val < 0:
                prev.next = cur.next
                cur.next = head
                head = cur
                cur = prev.next
            else:
                prev, cur = cur, cur.next
        return head
```

## Solution 2: Split, prepare, merge

**Intuition:** this follows the same three-step template as merge sort on a linked list (and [143. Reorder List](../0143-reorder-list/solutions.md)):

1. **Split:** go through the list once and split it into a negatives list and a non-negatives list. Keep the original order in both, and give each list its own dummy head and tail.
2. **Prepare:** reverse the negatives list, so it goes from decreasing to increasing.
3. **Merge:** both lists are now sorted, and every negative is smaller than every non-negative. So the merge is just joining them: the tail of the reversed negatives points to the head of the non-negatives.

```
split:    neg: -5 → -10        pos: 0 → 2 → 5 → 10
prepare:  neg: -10 → -5        pos: 0 → 2 → 5 → 10
merge:    -10 → -5 → 0 → 2 → 5 → 10
```

The first negative is the tail of the reversed list, so save it (`tail = neg.next`) before reversing. If there are no negatives, return the non-negatives list as it is.

**Time complexity:** $O(n)$ - one pass to split, then a reverse over the negatives only.

**Space complexity:** $O(1)$ - two dummy nodes and a few pointers; no new nodes beyond those.

```python
class Solution:
    def sortLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 1. split
        neg, pos = ListNode(), ListNode()
        n, p = neg, pos
        c = head
        while c:
            if c.val < 0:
                n.next = c
                n = c
            else:
                p.next = c
                p = c
            c = c.next
        n.next = None
        p.next = None
        if not neg.next:
            return pos.next
        # 2. prepare: reverse the negatives
        tail = neg.next
        prv, c = None, neg.next
        while c:
            t = c.next
            c.next = prv
            prv = c
            c = t
        # 3. merge: join negatives then non-negatives
        tail.next = pos.next
        return prv
```
