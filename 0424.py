# Longest Reapeating Character Replacement

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        count = {}
        maxi = 0
        for right in range(len(s)):
            if s[right] not in count: # counting the frequency of characters
                count[s[right]] = 1
            else:
                count[s[right]] += 1
            while (right-left+1) - max(count.values()) > k: # shrinking the window
                count[s[left]] -= 1 #By length of current window  - maxi count of frequency
                left += 1
            length = right-left+1
            maxi = max(maxi,length)
        return maxi            
