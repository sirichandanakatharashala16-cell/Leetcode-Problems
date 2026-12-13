# contains Duplicate

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        d = {}
        count = 0
        for num in nums:
            if num in d:
                d[num] += 1
            else:
                d[num] = 1
        for key,value in d.items():
            if value >= 2:
                count += 1
        if count != 0:
            return True
        else:
            return False
        
