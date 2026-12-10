from collections import deque

class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        best = float('inf')
        for s in range(n):
            dist = [-1] * n
            par = [-1] * n
            dist[s] = 0
            q = deque([s])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        par[v] = u
                        q.append(v)
                    elif par[u] != v:
                        best = min(best, dist[u] + dist[v] + 1)
        return best if best != float('inf') else -1