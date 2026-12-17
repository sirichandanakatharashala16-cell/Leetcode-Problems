#Largest Rectangle in Histogram
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        """"
        n = len(heights)
        max_area = 0
        for i in range(n):
            h = heights[i]
            left = i
            while left > 0 and heights[left-1] >=h:
                left -= 1
            right = i
            while right < n-1 and heights[right+1] >=h:
                right += 1
            width = right-left+1
            max_area = max(max_area,h*width)
        return max_area
        """
        if not heights:
            return 0
        stack = []
        max_area = 0
        heights.append(0)
        for i in range(len(heights)):
            while stack and heights[i]<heights[stack[-1]]:
                h = heights[stack.pop()]
                if not stack:
                    width = i
                else:
                    width = i-stack[-1]-1
                max_area = max(max_area,h * width)
            stack.append(i)
        return max_area
