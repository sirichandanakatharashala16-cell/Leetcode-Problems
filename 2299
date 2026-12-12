# Strong Password Checker II

class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        n = len(password)
        if n < 8:
            return False
        symbols = "!@#$%^&*()-+"
        l_case = False
        u_case = False
        digit = False
        special_ch = False
        for i in range(n):
            if password[i].islower():
                l_case = True
            if password[i].isupper():
                u_case = True
            if password[i].isdigit():
                digit = True
            if password[i]  in symbols:
                special_ch = True
            if i > 0 and password[i]== password[i-1]:
                return False
        return l_case and u_case and digit and special_ch
