# Merge Strings Alternately

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        w1 = len(word1)
        w2 = len(word2)
        i = j = 0
        while i < w1 and j < w2:
            res.append(word1[i])
            res.append(word2[i])
            i += 1
            j += 1
        if i < w1:
            res.append(word1[i:])
        if i < w2:
            res.append(word2[i:])
        return "".join(res)
        
