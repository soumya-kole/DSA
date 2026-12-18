# 1190. Reverse Substrings Between Each Pair of Parentheses - Solutions

Let `n` be the length of `s`.

## Solution 1: Stack, reversing as each pair closes

Build the answer in a list `res`, copying letters as we go. Keep a stack of the positions in `res` where each currently open `(` started.

- On `(`: push `len(res)`, the position where this group's letters will begin.
- On `)`: pop the start position `i` and reverse `res[i:]` in place. Everything after `i` belongs to the group that just closed, and any inner groups were already reversed when they closed.
- On a letter: append it to `res`.

Since a pair is reversed as soon as it closes, inner pairs are always handled before outer ones, which is the required order.

For example, `"(u(love)i)"`: after `love)` the list is `u` + `evol`; after `i)` the whole list `uevoli` is reversed to `iloveu`.

**Time complexity:** $O(n^2)$ - each `)` may reverse up to $O(n)$ characters, and nesting can be up to $n / 2$ levels deep (e.g. `"((((abc))))"`).

**Space complexity:** $O(n)$ - for `res` and the stack.

```python
class Solution:
    def reverseParentheses(self, s: str) -> str:
        res = []
        stack = []
        for c in s:
            if c == "(":
                stack.append(len(res))
            elif c == ")":
                i = stack.pop()
                res[i:] = res[i:][::-1]
            else:
                res.append(c)
        return "".join(res)
```

## Solution 2: Wormhole (paired-index teleport)

Instead of physically reversing text, read `s` in the order the final answer would be read.

Think of each pair of parentheses as a **wormhole**: when the reader hits a bracket, it jumps to the matching bracket and **turns around**. Reading a group backwards is the same as reversing it. A nested group gets reversed twice (once by its own pair, once by the enclosing pair), and the reader handles that automatically by turning around twice.

1. **Pair the brackets.** In one pass with a stack, record `pair[i] = j` and `pair[j] = i` for every matching `(` at `i` and `)` at `j`.
2. **Walk.** Start at `i = 0` with direction `d = 1`. At each step:
   - If `s[i]` is a bracket, jump to `pair[i]` and flip the direction: `d = -d`.
   - Otherwise, append `s[i]` to the answer.
   - Then move one step: `i += d`.
3. Stop when `i` reaches `n`.

Trace for `"(u(love)i)"` (indices `0..9`, pairs `0↔9` and `2↔7`):

```
i=0 '('  jump to 9, d=-1   -> i=8
i=8 'i'  output "i"        -> i=7
i=7 ')'  jump to 2, d=+1   -> i=3
i=3..6   output "love"     -> i=7
i=7 ')'  jump to 2, d=-1   -> i=1
i=1 'u'  output "u"        -> i=0
i=0 '('  jump to 9, d=+1   -> i=10, done
```

Result: `"iloveu"`.

Each bracket is landed on exactly twice (once from each side) and each letter is output exactly once, so the walk is linear.

**Time complexity:** $O(n)$ - one pass to pair brackets, one walk that visits each index a constant number of times.

**Space complexity:** $O(n)$ - for the pair array, the stack and the output.

```python
class Solution:
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        pair = [0] * n
        stack = []
        for i, c in enumerate(s):
            if c == "(":
                stack.append(i)
            elif c == ")":
                j = stack.pop()
                pair[i], pair[j] = j, i

        res = []
        i, d = 0, 1
        while i < n:
            if s[i] in "()":
                i = pair[i]
                d = -d
            else:
                res.append(s[i])
            i += d
        return "".join(res)
```
