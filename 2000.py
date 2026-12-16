# Reverse Prefix of Word

class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        stack = []
        for i in range(len(word)):
            stack.append(word[i])
            if word[i] == ch:
                rev = ""
                while len(stack) > 0:
                    x = stack.pop()
                    rev += x
                return rev + word[i+1:]
        return word
