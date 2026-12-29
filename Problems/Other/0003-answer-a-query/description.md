---
difficulty: Medium
tags:
    - Array
    - Binary Search
    - Heap (Priority Queue)
    - Ordered Set
---

# [3. Answer a Query](https://github.com/soumya-kole/InterviewQuestions/blob/main/Meta_Answer_a_Query.py)

## Description

Imagine a length-`N` array of booleans, initially all `false`. Over time, some values are set to `true`, and at various points in time you would like to find the location of the nearest `true` to the right of given indices.

You will receive `Q` queries, each of which has a type and a value. **SET** queries have `type = 1` and **GET** queries have `type = 2`.

- When you receive a SET query, the value of the query denotes an index in the array that is set to `true`. Note that these indices start at `1`.
- When you receive a GET query, you must return the smallest index that contains a `true` value that is greater than or equal to the given index, or `-1` if no such index exists.

Return an array containing the results of all GET queries, in order.

### Example 1:

```
Input: queries = [[2,3],[1,2],[2,1],[2,3],[2,2]], N = 5
Output: [-1,2,-1,2]
Explanation:
The initial state of the array is [false, false, false, false, false].
GET 3: no values in the array are true, so the answer is -1.
SET 2: index 2 is set to true. The array is now [false, true, false, false, false].
GET 1: the nearest true value at or to the right of index 1 is at index 2.
GET 3: no values at or to the right of index 3 are true, so the answer is -1.
GET 2: the value at index 2 is true, so the answer is 2.
```

### Constraints:

- `1 <= N <= 10^9`
- `1 <= Q <= 5 * 10^5`
- `queries[i] = [type, index]`, where `type` is `1` or `2`
- `1 <= index <= N`
