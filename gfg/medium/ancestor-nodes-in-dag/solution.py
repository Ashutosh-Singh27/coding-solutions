class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        n = len(adj)
        res = [[] for _ in range(n)]

        for u in range(n):
            visited = [False] * n
            stack = list(adj[u])
            while stack:
                v = stack.pop()
                if visited[v]:
                    continue
                visited[v] = True
                res[v].append(u)
                stack.extend(adj[v])

        return res