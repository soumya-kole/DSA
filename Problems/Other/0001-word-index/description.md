---
difficulty: Easy
tags:
    - Hash Table
    - String
    - Counting
---

# [1. Word Index](https://github.com/soumya-kole/InterviewQuestions/blob/main/Word_Index.py)

## Description

You are given a list of documents `docs`, where each document `docs[i]` is a string of words separated by single spaces.

Build a **keyword index**: a mapping from each word to another mapping, from the index `i` of every document that contains the word to the number of times the word appears in `docs[i]`.

Documents that do not contain a word must not appear in that word's mapping. Words are **case-sensitive**: `"Hello"` and `"hello"` are different words.

### Example 1:

```
Input: docs = ["Hello world", "world of python", "python is a snake"]
Output: {"Hello": {0: 1}, "world": {0: 1, 1: 1}, "of": {1: 1}, "python": {1: 1, 2: 1}, "is": {2: 1}, "a": {2: 1}, "snake": {2: 1}}
Explanation: "world" appears once in document 0 and once in document 1. "python" appears once in document 1 and once in document 2.
```

### Example 2:

```
Input: docs = ["a a b", "b a"]
Output: {"a": {0: 2, 1: 1}, "b": {0: 1, 1: 1}}
Explanation: "a" appears twice in document 0, so its count there is 2.
```

### Constraints:

- `0 <= docs.length <= 10^4`
- `1 <= docs[i].length <= 10^4`
- `docs[i]` consists of English letters separated by single spaces, with no leading or trailing spaces.
