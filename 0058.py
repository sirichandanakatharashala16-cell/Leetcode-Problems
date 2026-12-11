# Length of Last Word

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        max = 0
        words = s.split()
        if len(words) > max:
            max = len(words[-1])
        return max
        
