# Fair Candy Swap

class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        sumA = sum(aliceSizes)
        sumB = sum(bobSizes)
        diff = (sumB - sumA) // 2

        for x in aliceSizes:
            y = x + diff
            if y in bobSizes:
                return [x,y]
