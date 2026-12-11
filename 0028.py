# Find the Index of the First Occurrence in a String

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        k = len(needle)
        for i in range(len(haystack)-k+1):
            j = 0
            while j < k and haystack[i+j] == needle[j]:
                j+= 1
            if j == k:
                return i
        return -1

        # return haystack.find(needle)
        
