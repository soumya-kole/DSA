---
difficulty: Hard
tags:
    - Two Pointers
    - Design
    - Sorting
    - Heap (Priority Queue)
    - Data Stream
---

# [2. Median Finder](https://github.com/soumya-kole/InterviewQuestions/blob/main/Meta_MedianFinder.py)

## Description

The **median** is the middle value in a sorted list of numbers. If the list has an even number of values, there is no single middle value, and the median is the mean of the two middle values.

- For `[2, 3, 4]`, the median is `3`.
- For `[2, 3]`, the median is `(2 + 3) / 2 = 2.5`.

Implement the `MedianFinder` class:

- `MedianFinder()` initializes the object with no numbers.
- `void add_number(int num)` adds the integer `num` from the data stream.
- `double find_median()` returns the median of all numbers added so far.

### Example 1:

```
Input
["MedianFinder", "add_number", "add_number", "add_number", "add_number", "find_median"]
[[], [5], [1], [9], [7], []]
Output
[null, null, null, null, null, 6.0]

Explanation
MedianFinder medianFinder = new MedianFinder();
medianFinder.add_number(5);    // numbers = [5]
medianFinder.add_number(1);    // numbers = [1, 5]
medianFinder.add_number(9);    // numbers = [1, 5, 9]
medianFinder.add_number(7);    // numbers = [1, 5, 7, 9]
medianFinder.find_median();    // return 6.0, i.e. (5 + 7) / 2
```

### Example 2:

```
Input
["MedianFinder", "add_number", "add_number", "find_median", "add_number", "find_median"]
[[], [1], [2], [], [3], []]
Output
[null, null, null, 1.5, null, 2]

Explanation
MedianFinder medianFinder = new MedianFinder();
medianFinder.add_number(1);    // numbers = [1]
medianFinder.add_number(2);    // numbers = [1, 2]
medianFinder.find_median();    // return 1.5, i.e. (1 + 2) / 2
medianFinder.add_number(3);    // numbers = [1, 2, 3]
medianFinder.find_median();    // return 2
```

### Constraints:

- `-10^5 <= num <= 10^5`
- At least one number is added before `find_median` is called.
- At most `5 * 10^4` calls in total are made to `add_number` and `find_median`.
