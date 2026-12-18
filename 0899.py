# Orderly Queue

class Solution:
    def orderlyQueue(self, s: str, k: int) -> str:
        if k == 1:
            l = []
            for i in range(len(s)):
                new = s[i:] + s[:i]
                l.append(new)
            return min(l)
        else:
            return "".join(sorted(s))
        
