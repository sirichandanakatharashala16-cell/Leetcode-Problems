# Assign Cookies

class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        i = 0
        j = 0
        matched = 0
        while i < len(g) and j < len(s):
            if s[j] >= g[i]:
                matched += 1
                i += 1
                j += 1
            elif s[j] < g[i]:
                j += 1
        return matched
        
