# Add Strings

class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        while len(num1) < len(num2):
            num1 = "0" + num1
        while len(num2) < len(num1):
            num2 = "0" + num2
        res = ""
        carry = 0
        left = len(num1)-1
        right = len(num2)-1
        while left >=0 or right >=0:
            s = int(num1[left]) + int(num2[right]) + carry
            res = str(s % 10) + res
            carry = s // 10
            left -= 1
            right -= 1
        if carry:
            res = str(carry) + res
        return res
