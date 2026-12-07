class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        INF = float('inf')
        dist = [INF] * V
        dist[src] = 0

        for _ in range(k + 1):
            new = dist[:]  # copy so this round only extends paths by one edge
            for u, v, w in edges:
                if dist[u] != INF and dist[u] + w < new[v]:
                    new[v] = dist[u] + w
            dist = new

        return -1 if dist[dst] == INF else dist[dst]