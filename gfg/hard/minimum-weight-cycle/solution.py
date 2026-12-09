import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        INF = float('inf')

        # collect each undirected edge once
        edges = []
        for u in range(n):
            for v, w in adj[u]:
                if u < v:
                    edges.append((u, v, w))

        ans = INF
        for a, b, w in edges:
            # Dijkstra from a to b, skipping the edge (a, b, w)
            dist = [INF] * n
            dist[a] = 0
            pq = [(0, a)]
            skipped = False
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == b:
                    break
                if d + w >= ans:   # pruning
                    break
                for v, wt in adj[u]:
                    # skip only one copy of the edge a-b with weight w
                    if not skipped and u == a and v == b and wt == w:
                        skipped = True
                        continue
                    if u == b and v == a and wt == w and skipped:
                        pass
                    nd = d + wt
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            if dist[b] != INF:
                ans = min(ans, dist[b] + w)

        return ans if ans != INF else -1