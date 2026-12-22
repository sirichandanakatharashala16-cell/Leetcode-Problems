# Find Eventual Safe States

class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        v = len(graph)
        adjlist = [[] for i in range(v)]
        indegree = [0] * v
        for node in range(v):
            for n in graph[node]:
                adjlist[n].append(node)
                indegree[node] += 1

        queue = []
        res = []
        for node in range(v):
            if indegree[node] == 0:
                queue.append(node)
        while queue:
            node = queue.pop(0)
            res.append(node)
            for n in adjlist[node]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    queue.append(n)
        return sorted(res)
