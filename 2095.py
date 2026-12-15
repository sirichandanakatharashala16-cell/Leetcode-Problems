# Delete the Middle Node of a Linked List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        n = 0
        temp = head
        while temp:
            n += 1
            temp = temp.next
        if n == 1:
            return None
        mid = (n//2)+1
        temp = head
        prev = None
        i = 1
        while i < mid:
            prev = temp
            temp = temp.next
            i += 1
        prev.next = temp.next
        return head
