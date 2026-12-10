# Maximum Sum Circular Subarray

class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)
        cur_sum = 0
        max_sum = nums[0]
        cur_min = 0
        min_sum = nums[0]

        for i in range(len(nums)):
            cur_sum = max(cur_sum + nums[i],nums[i])
            max_sum = max(max_sum,cur_sum)

            cur_min = min(cur_min + nums[i],nums[i])
            min_sum = min(min_sum,cur_min)

        if max_sum < 0:
            return max_sum
        return max(max_sum,total-min_sum)
