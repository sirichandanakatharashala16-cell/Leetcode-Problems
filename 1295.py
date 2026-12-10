# Find Numbers with Even Number of Digits

class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        maxi = 0
        for i in nums:
            a = len(str(i))
            if a % 2 == 0:
                count+= 1
                maxi = max(maxi,count)
        return count
        
