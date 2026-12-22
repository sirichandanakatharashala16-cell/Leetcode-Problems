# Sort Array By Parity II

class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        res = [0] * len(nums)
        even_idx = 0
        odd_idx = 1
        for num in nums:
            if num % 2 == 0:
                res[even_idx] = num
                even_idx += 2
            else:
                res[odd_idx] = num
                odd_idx += 2
        return res
        
