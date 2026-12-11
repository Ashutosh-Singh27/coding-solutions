from collections import deque

class Solution:
    def diameter(self, adj: list) -> int:
        def bfs(start):
            dist = {start: 0}
            q = deque([start])
            last = start
            while q:
                u = q.popleft()
                last = u
                for v in adj[u]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        q.append(v)
            return last, dist[last]

        far, _ = bfs(0)
        _, d = bfs(far)
        return d