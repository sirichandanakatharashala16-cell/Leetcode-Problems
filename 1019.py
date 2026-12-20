# Next Greater Node In Linked List

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:
        arr = []
        temp = head
        while temp:
            arr.append(temp.val)
            temp = temp.next
        result = [0] * len(arr)
        stack = []
        for i in range(len(arr)):
            while stack and arr[i] > arr[stack[-1]]:
                j = stack.pop()
                result[j] = arr[i]
            stack.append(i)
        return result
        
