#  Find Center of Star Graph

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return edges[0][edges[0][1] in edges[1]]
        """
        degree = {}
        target = len(edges)
        for u,v in edges:
            degree[u] = degree.get(u,0)+1
            degree[v] = degree.get(v,0)+1
        for node,count in degree.items():
            if count == target:
                return node
        return None        
        """
