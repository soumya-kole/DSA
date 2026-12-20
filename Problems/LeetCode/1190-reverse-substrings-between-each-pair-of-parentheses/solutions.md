# 1190. Reverse Substrings Between Each Pair of Parentheses - Solutions

Let `n` be the length of `s`.

## Solution 1: Stack of strings, reversing as each pair closes

Keep `cur`, the text of the group we are currently inside, and a stack `stk` of the text each enclosing group had built up before the current group opened.

- On `(`: a new group starts. Push `cur` onto `stk` to save it, and start the new group with `cur = ""`.
- On `)`: the current group is finished. Reverse it and glue it onto the end of the saved text of the enclosing group: `cur = stk.pop() + cur[::-1]`. Any inner groups were already reversed when they closed, so they are now part of `cur`.
- On a letter: `cur += c`.

Since a group is reversed as soon as it closes, inner groups are always handled before outer ones, which is the required order. At the end the stack is empty and `cur` is the answer.

Trace for `s = "(ed(et(oc))el)"`:

| # | char | action | `stk` after | `cur` after |
|---|------|--------|-------------|-------------|
| 1 | `(` | push `""` | `[""]` | `""` |
| 2 | `e` | add | `[""]` | `"e"` |
| 3 | `d` | add | `[""]` | `"ed"` |
| 4 | `(` | push `"ed"` | `["", "ed"]` | `""` |
| 5 | `e` | add | `["", "ed"]` | `"e"` |
| 6 | `t` | add | `["", "ed"]` | `"et"` |
| 7 | `(` | push `"et"` | `["", "ed", "et"]` | `""` |
| 8 | `o` | add | `["", "ed", "et"]` | `"o"` |
| 9 | `c` | add | `["", "ed", "et"]` | `"oc"` |
| 10 | `)` | `"et"` + reverse(`"oc"`) = `"et"` + `"co"` | `["", "ed"]` | `"etco"` |
| 11 | `)` | `"ed"` + reverse(`"etco"`) = `"ed"` + `"octe"` | `[""]` | `"edocte"` |
| 12 | `e` | add | `[""]` | `"edoctee"` |
| 13 | `l` | add | `[""]` | `"edocteel"` |
| 14 | `)` | `""` + reverse(`"edocteel"`) = `"leetcode"` | `[]` | `"leetcode"` |

Output: `"leetcode"`

**Time complexity:** $O(n^2)$ - each `)` reverses and copies up to $O(n)$ characters, and nesting can be up to $n / 2$ levels deep (e.g. `"((((abc))))"`).

**Space complexity:** $O(n)$ - the saved strings on the stack plus `cur` hold at most $n$ characters in total.

```python
class Solution:
    def reverseParentheses(self, s: str) -> str:
        stk = []
        cur = ""
        for c in s:
            if c == "(":
                stk.append(cur)
                cur = ""
            elif c == ")":
                cur = stk.pop() + cur[::-1]
            else:
                cur += c
        return cur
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
