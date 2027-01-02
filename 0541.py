# Reverse String II

class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        arr = list(s)
        start = 0
        while start< len(arr):
            left = start
            right = min(left+k-1,len(arr)-1)
            while left < right:
                arr[left],arr[right] = arr[right],arr[left]
                left += 1
                right -= 1
            start += 2 *k
        return "".join(arr)

        """
        arr = list(s)
        for i in range(0, len(arr), 2*k):
            arr[i:i+k] = arr[i:i+k][::-1]
        return "".join(arr)
        """
        

        


        
