# Find all numbers disappered in an array

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        seen = set(nums)
        n = len(nums)
        missing = []
        for i in range(1,n+1):
            if i not in seen:
                missing.append(i)
        return missing
