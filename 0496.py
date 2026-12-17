#  Next Greater Element I

class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        result = []
        greater = {}
        s = len(nums1)
        for i in nums2:
            while stack and stack[-1] < i:
                num = stack.pop()
                greater[num] = i
            stack.append(i)
        for i in nums1:
            if i in greater:
                result.append(greater[i])
            else:
                result.append(-1)
        return result
        
