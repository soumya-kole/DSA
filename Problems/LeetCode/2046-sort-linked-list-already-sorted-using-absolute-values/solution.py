from typing import List, Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]:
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
        ([0, 2, -5, 5, 10, -10], [-10, -5, 0, 2, 5, 10]),
        ([0, 1, 2], [0, 1, 2]),
        ([1], [1]),
        ([-1], [-1]),
        ([-1, -2, -3], [-3, -2, -1]),
        ([-1, 1, -2, 2], [-2, -1, 1, 2]),
        ([1, -1, -1, 1], [-1, -1, 1, 1]),
        ([0, -5000, 5000], [-5000, 0, 5000]),
    ]

    passed = 0
    for i, (values, expected) in enumerate(test_cases, 1):
        result = to_list(solution.sortLinkedList(build_list(values)))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"Test case {i}: {status} | head={values} | expected={expected} | got={result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")
