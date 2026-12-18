import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        INF = float('inf')

        # Dijkstra from dest
        d = [INF] * (n + 1)
        d[dest] = 0
        pq = [(0, dest)]
        while pq:
            dist, u = heapq.heappop(pq)
            if dist > d[u]:
                continue
            for v, w in adj[u - 1]:
                if dist + w < d[v]:
                    d[v] = dist + w
                    heapq.heappush(pq, (d[v], v))

        if d[src] == INF:
            return [-1]

        # Greedy walk: smallest neighbor that stays on a shortest path
        path = [src]
        u = src
        while u != dest:
            best = None
            for v, w in adj[u - 1]:
                if w + d[v] == d[u] and (best is None or v < best):
                    best = v
            path.append(best)
            u = best

        return path