# Second Largest Digit in a String

class Solution:
    def secondHighest(self, s: str) -> int:
        l = []
        maxi = -1
        sec_maxi = -1
        for i in s:
            if i.isnumeric():
                val = int(i)
                if val not in l:
                    l.append(val)
        for j in l:
            if j > maxi:
                sec_maxi = maxi
                maxi = j
            elif j > sec_maxi:
                sec_maxi = j
        return sec_maxi
