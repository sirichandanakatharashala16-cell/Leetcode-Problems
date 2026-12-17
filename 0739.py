#  Daily Temperatures

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        temp = temperatures 
        stack = []
        ans = [0] * len(temp)
        for i in range(len(temp)):
            while len(stack) > 0 and temp[i] > temp[stack[-1]]:
                prev = stack.pop()
                ans[prev] = i- prev
            stack.append(i)
        return ans
        
