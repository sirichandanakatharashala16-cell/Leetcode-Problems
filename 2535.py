#  Difference Between Element Sum and Digit Sum of an Array

class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        element_sum= sum(nums)
        digit = 0
        for i in range(len(nums)):
            while nums[i] > 0:
                rem = nums[i] % 10
                digit += rem
                nums[i]= nums[i] //10
        return element_sum - digit

        
        
