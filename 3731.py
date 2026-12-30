# Find Missing Elements

class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        l = []
        maxi = float('-inf')
        mini = float('+inf')
        for i in nums:
            maxi = max(maxi,i)
            mini = min(mini,i)
        nums_set = set(nums)
        for j in range(int(mini),int(maxi)+1):
            if j not in nums_set:
                l.append(j)
        return l
