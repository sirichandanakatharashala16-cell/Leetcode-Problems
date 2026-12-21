# Number of Provinces

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        adjlist = [[] for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                if isConnected[i][j] == 1:
                    adjlist[i].append(j)
                    adjlist[j].append(i)
        visited = [False]*n
        count = 0
        for i in range(n):
            if not visited[i]:
                self.dfs(i,adjlist,visited)
                count += 1
        return count
    def dfs(self,node,adjlist,visited):
        if visited[node] is True:
            return
        visited[node] = True
        for neighbor in adjlist[node]:
            if not visited[neighbor]:
                self.dfs(neighbor,adjlist,visited)

        
