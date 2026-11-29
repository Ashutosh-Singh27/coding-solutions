from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 0

        dist = [-1] * len(adj)
        dist[u] = 0
        q = deque([u])

        while q:
            node = q.popleft()
            for nei in adj[node]:
                if dist[nei] == -1:
                    dist[nei] = dist[node] + 1
                    if nei == v:
                        return dist[nei]
                    q.append(nei)

        return -1