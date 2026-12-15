# Excel Sheet Column Title

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        string = ""
        cn = columnNumber
        while cn > 0:
            cn -= 1
            rem = cn % 26
            string = chr(rem + 65)+string
            cn //=26
        return string
