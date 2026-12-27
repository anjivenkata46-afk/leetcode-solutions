import random


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def __init__(self, head: Optional[ListNode]):
        self.head = head

    def getRandom(self) -> int:
        reservoir = self.head.val
        curr = self.head.next
        count = 1

        while curr:
            count += 1
            if random.randrange(count) == 0:
                reservoir = curr.val
            curr = curr.next

        return reservoir
        