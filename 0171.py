# Excel Sheet Column Number

class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        nums = 0
        for i in columnTitle:
            rem = ord(i)-65+1
            nums = nums * 26 + rem
        return nums
