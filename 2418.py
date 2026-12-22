#  Sort the People

class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        d = {}
        for i in range(len(names)):
            d[heights[i]] = names[i]
        sorted_height = sorted(d.keys(),reverse =True)
        result = []
        for h in sorted_height:
            result.append(d[h])
        return result
