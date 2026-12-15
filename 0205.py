# Isomorphic Strings

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d1 = {} # d1 stores mapping from s to t.
        d2 = {} # d2 stores mapping from t to s
        for i in range(len(s)):
            if s[i] in d1:
                if d1[s[i]] != t[i]:
                    return False
            else:
                d1[s[i]] = t[i]
            if t[i] in d2:
                if d2[t[i]] != s[i]:
                    return False
            else:
                d2[t[i]] = s[i]
        return True
