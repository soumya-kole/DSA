# 1. Word Index - Solutions

Let `L` be the total number of characters across all documents.

## Solution 1: Nested defaultdict

Use a dictionary of dictionaries, `d[word][i]` = how many times `word` appears in `docs[i]`. Making both levels `defaultdict`s means a missing word or a missing document index starts at `0` automatically, so every occurrence is just `d[w][i] += 1`.

Go through the documents with `enumerate` to get each index `i`, split each one on spaces, and count every word.

Trace for `docs = ["a a b", "b a"]`:

| `i` | word | `d` after |
|-----|------|-----------|
| 0 | `a` | `{a: {0: 1}}` |
| 0 | `a` | `{a: {0: 2}}` |
| 0 | `b` | `{a: {0: 2}, b: {0: 1}}` |
| 1 | `b` | `{a: {0: 2}, b: {0: 1, 1: 1}}` |
| 1 | `a` | `{a: {0: 2, 1: 1}, b: {0: 1, 1: 1}}` |

A `defaultdict` compares equal to a plain `dict` with the same contents, so it can be returned directly.

**Time complexity:** $O(L)$ - splitting and hashing every word touches each character a constant number of times.

**Space complexity:** $O(L)$ - one entry per distinct (word, document) pair, plus the words themselves.

```python
from collections import defaultdict

class Solution:
    def keywordIndex(self, docs: List[str]) -> Dict[str, Dict[int, int]]:
        d = defaultdict(lambda: defaultdict(int))
        for i, doc in enumerate(docs):
            for w in doc.split(" "):
                d[w][i] += 1
        return d
```

## Solution 2: Count each document, then merge

Count the words of one document at a time with `Counter`, then copy each count into the index under that document's number. Each `(word, i)` pair is written exactly once, and the outer level can be a plain `dict` using `setdefault`.

**Time complexity:** $O(L)$ - same work as Solution 1, split into a counting pass and a merging pass per document.

**Space complexity:** $O(L)$ - the index, plus one document's `Counter` at a time.

```python
from collections import Counter

class Solution:
    def keywordIndex(self, docs: List[str]) -> Dict[str, Dict[int, int]]:
        d = {}
        for i, doc in enumerate(docs):
            for w, cnt in Counter(doc.split(" ")).items():
                d.setdefault(w, {})[i] = cnt
        return d
```
