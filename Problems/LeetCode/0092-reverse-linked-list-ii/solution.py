from typing import List, Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        pass


def build_list(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> List[int]:
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (([1, 2, 3, 4, 5], 2, 4), [1, 4, 3, 2, 5]),
        (([5], 1, 1), [5]),
        (([3, 5], 1, 2), [5, 3]),
        (([1, 2, 3, 4, 5], 1, 5), [5, 4, 3, 2, 1]),
        (([1, 2, 3, 4, 5], 1, 3), [3, 2, 1, 4, 5]),
        (([1, 2, 3, 4, 5], 3, 5), [1, 2, 5, 4, 3]),
        (([1, 2, 3, 4, 5], 3, 3), [1, 2, 3, 4, 5]),
        (([-500, 0, 500], 2, 3), [-500, 500, 0]),
    ]

    passed = 0
    for i, ((values, left, right), expected) in enumerate(test_cases, 1):
        result = to_list(solution.reverseBetween(build_list(values), left, right))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | head={values}, left={left}, right={right} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
