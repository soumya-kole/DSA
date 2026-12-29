# 92. Reverse Linked List II - Solutions

Let `n` be the number of nodes in the list.

## Solution 1: Walk, reverse, reconnect (one pass)

**Intuition:** split the job into three steps. Walk to the node just before position `left`, reverse the `right - left + 1` nodes after it with the usual reverse-a-list loop, then stitch the reversed piece back between the parts on either side.

![Walk, reverse and reconnect for head = [1,2,3,4,5], left = 2, right = 4](reverse-steps.png)

1. **Walk:** put a dummy node `d` in front of `head`, so there is always a node before position `left` (even when `left = 1`). Starting at `d`, step `left - 1` times; `before` is now the node just before the section, and `before.next` is the section's first node.
2. **Reverse:** run the standard reverse loop with `p = None, c = before.next` for exactly `right - left + 1` nodes. Afterwards:
   - `p` is the section's last node, which is now its new head (`4`),
   - `c` is the first node after the section (`5`),
   - `before.next` still points to the section's old first node (`2`), which is now its tail and points to `None`.
3. **Reconnect**, tail first, then head:
   - `before.next.next = c` - the new tail (`2`) points to the rest of the list (`5`),
   - `before.next = p` - `before` (`1`) points to the new head (`4`).

   The order matters: `before.next` is the only handle left on the new tail, so it has to be used before it is overwritten.

Return `d.next`, not `head`: if `left = 1`, the original head has moved inside the reversed section.

**Time complexity:** $O(n)$ - we walk at most `n` nodes to reach `before`, and reverse at most `n` nodes, touching each node once in a single pass.

**Space complexity:** $O(1)$ - only a handful of pointers (`d`, `before`, `p`, `c`, `t`); the list is rewired in place.

```python
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        d = ListNode(0, head)
        # walk
        before = d
        for _ in range(left - 1):
            before = before.next
        # reverse
        p, c = None, before.next
        for _ in range(right - left + 1):
            t = c.next
            c.next = p
            p = c
            c = t
        # reconnect
        before.next.next = c
        before.next = p
        return d.next
```
