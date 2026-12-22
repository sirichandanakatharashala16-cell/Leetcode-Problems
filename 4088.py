# Difference Between Peaks and Valleys

class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        peek_values = 0
        valley = 0
        for i in range(1,len(nums)-1):
            if nums[i] > nums[i-1] and nums[i] > nums[i+1]:
                peek_values += nums[i]
            elif nums[i] < nums[i-1] and nums[i] < nums[i+1]:
                valley += nums[i]
        return peek_values - valley

            

        
