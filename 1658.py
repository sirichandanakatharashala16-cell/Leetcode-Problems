# Minimum Operations to Reduce X to Zero

class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) -x
        if target == 0:
            return len(nums)
        i = 0
        total = 0
        ans = 0
        for j in range(len(nums)):
            total += nums[j]
            while i <= j and total > target:
                total -= nums[i]
                i += 1
            if total == target:
                ans = max(ans, j-i+1)
        if ans == 0 and target != 0:
            return -1
        return len(nums) - ans
