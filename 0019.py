# Remove Nth Node From End of List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp = head
        count = 0
        while temp:
            count += 1
            temp = temp.next
            pos = count - n
        if pos == 0:
            return head.next
        temp = head
        prev = None
        for i in range(pos):
            prev = temp
            temp = temp.next
        prev.next = temp.next
        return head
        
