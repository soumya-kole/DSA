# DSA

A collection of LeetCode-style problems and solutions in Python, plus math concept notes, managed with [uv](https://docs.astral.sh/uv/).

This focuses on problems locked behind LeetCode's "Subscribe to unlock" paywall (premium-only problems), along with other interesting problems not available on LeetCode itself.

## Structure

- `Problems/LeetCode/` — LeetCode problems
- `Problems/Other/` — non-LeetCode problems, following the same per-problem structure
- `Math/` — markdown notes on math concepts

Each problem lives in its own folder, named `<zero-padded-number>-<kebab-case-title>` (e.g. `Problems/LeetCode/0252-meeting-rooms`), containing:

- `description.md` — the problem statement, examples, and constraints
- `solutions.md` — one or more approaches, each with an explanation and time/space complexity
- `solution.py` — a skeleton with the LeetCode-style class/method signature (bodies left empty for practice; the full solutions are in `solutions.md`), plus a `__main__` block that runs a set of test cases and prints a `PASS`/`FAIL` result for each, followed by a summary count

## Usage

Run a problem's solution against its test cases:

```sh
uv run <path-to-problem>/solution.py
```

For example:

```sh
uv run Problems/LeetCode/0252-meeting-rooms/solution.py
```

## Problems

### LeetCode

| # | Title | Difficulty |
|---|-------|------------|
| 11 | [Container With Most Water](Problems/LeetCode/0011-container-with-most-water/description.md) | Medium |
| 39 | [Combination Sum](Problems/LeetCode/0039-combination-sum/description.md) | Medium |
| 40 | [Combination Sum II](Problems/LeetCode/0040-combination-sum-ii/description.md) | Medium |
| 47 | [Permutations II](Problems/LeetCode/0047-permutations-ii/description.md) | Medium |
| 84 | [Largest Rectangle in Histogram](Problems/LeetCode/0084-largest-rectangle-in-histogram/description.md) | Hard |
| 92 | [Reverse Linked List II](Problems/LeetCode/0092-reverse-linked-list-ii/description.md) | Medium |
| 143 | [Reorder List](Problems/LeetCode/0143-reorder-list/description.md) | Medium |
| 162 | [Find Peak Element](Problems/LeetCode/0162-find-peak-element/description.md) | Medium |
| 163 | [Missing Ranges](Problems/LeetCode/0163-missing-ranges/description.md) | Easy |
| 215 | [Kth Largest Element in an Array](Problems/LeetCode/0215-kth-largest-element-in-an-array/description.md) | Medium |
| 216 | [Combination Sum III](Problems/LeetCode/0216-combination-sum-iii/description.md) | Medium |
| 252 | [Meeting Rooms](Problems/LeetCode/0252-meeting-rooms/description.md) | Easy |
| 253 | [Meeting Rooms II](Problems/LeetCode/0253-meeting-rooms-ii/description.md) | Medium |
| 286 | [Walls and Gates](Problems/LeetCode/0286-walls-and-gates/description.md) | Medium |
| 339 | [Nested List Weight Sum](Problems/LeetCode/0339-nested-list-weight-sum/description.md) | Medium |
| 348 | [Design Tic-Tac-Toe](Problems/LeetCode/0348-design-tic-tac-toe/description.md) | Medium |
| 365 | [Water and Jug Problem](Problems/LeetCode/0365-water-and-jug-problem/description.md) | Medium |
| 378 | [Kth Smallest Element in a Sorted Matrix](Problems/LeetCode/0378-kth-smallest-element-in-a-sorted-matrix/description.md) | Medium |
| 399 | [Evaluate Division](Problems/LeetCode/0399-evaluate-division/description.md) | Medium |
| 408 | [Valid Word Abbreviation](Problems/LeetCode/0408-valid-word-abbreviation/description.md) | Easy |
| 560 | [Subarray Sum Equals K](Problems/LeetCode/0560-subarray-sum-equals-k/description.md) | Medium |
| 703 | [Kth Largest Element in a Stream](Problems/LeetCode/0703-kth-largest-element-in-a-stream/description.md) | Easy |
| 723 | [Candy Crush](Problems/LeetCode/0723-candy-crush/description.md) | Medium |
| 772 | [Basic Calculator III](Problems/LeetCode/0772-basic-calculator-iii/description.md) | Hard |
| 830 | [Positions of Large Groups](Problems/LeetCode/0830-positions-of-large-groups/description.md) | Easy |
| 1060 | [Missing Element in Sorted Array](Problems/LeetCode/1060-missing-element-in-sorted-array/description.md) | Medium |
| 1099 | [Two Sum Less Than K](Problems/LeetCode/1099-two-sum-less-than-k/description.md) | Easy |
| 1152 | [Analyze User Website Visit Pattern](Problems/LeetCode/1152-analyze-user-website-visit-pattern/description.md) | Medium |
| 1190 | [Reverse Substrings Between Each Pair of Parentheses](Problems/LeetCode/1190-reverse-substrings-between-each-pair-of-parentheses/description.md) | Medium |
| 1842 | [Next Palindrome Using Same Digits](Problems/LeetCode/1842-next-palindrome-using-same-digits/description.md) | Hard |
| 2046 | [Sort Linked List Already Sorted Using Absolute Values](Problems/LeetCode/2046-sort-linked-list-already-sorted-using-absolute-values/description.md) | Medium |
| 2336 | [Smallest Number in Infinite Set](Problems/LeetCode/2336-smallest-number-in-infinite-set/description.md) | Medium |
| 2645 | [Minimum Additions to Make Valid String](Problems/LeetCode/2645-minimum-additions-to-make-valid-string/description.md) | Medium |
| 3737 | [Count Subarrays With Majority Element I](Problems/LeetCode/3737-count-subarrays-with-majority-element-i/description.md) | Medium |

### Other

| # | Title | Difficulty |
|---|-------|------------|
| 1 | [Word Index](Problems/Other/0001-word-index/description.md) | Easy |
| 2 | [Median Finder](Problems/Other/0002-median-finder/description.md) | Hard |
| 3 | [Answer a Query](Problems/Other/0003-answer-a-query/description.md) | Medium |

## Math

- [Sequences & Series](Math/sequences-and-series.md)
- [Combinations & Permutations](Math/combinations-and-permutations.md)
