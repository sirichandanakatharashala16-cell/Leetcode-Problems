# Majority Element

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dici = {}
        for i in range (len(nums)):
            if nums[i] in dici:
                dici[nums[i]] += 1
            else:
                dici[nums[i]] = 1
        for key,value in dici.items():
            if value > len(nums)/2:
                return key
        
