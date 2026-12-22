# Minimum Deletions for At Most K Distinct Characters

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        for ch in s:
            if ch not in d:
                d[ch] = 1
            else:
                d[ch] += 1
        extra = len(d)-k
        if extra <= 0:
            return 0
        counts = sorted(d.values())
        deletion = 0
        for i in range(extra):
            deletion += counts[i]
        return deletion
        
        
