#  Minimum Value to Get Positive Step by Step Sum

class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        curr = 0
        min_prefix = 0
        for x in nums:
            curr += x
            if curr < min_prefix:
                min_prefix = curr
        return max(1,1-min_prefix)
        
