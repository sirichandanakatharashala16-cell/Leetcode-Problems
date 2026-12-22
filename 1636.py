# Sort Array by Increasing Frequency

class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        d = {}
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        return sorted(nums,key=lambda x: (d[x],-x))
        
