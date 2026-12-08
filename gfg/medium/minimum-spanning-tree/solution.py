import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        visited = [False] * len(adj)
        heap = [(0, 0)]  # (weight, vertex)
        total = 0

        while heap:
            w, u = heapq.heappop(heap)
            if visited[u]:
                continue

            visited[u] = True
            total += w

            for v, wt in adj[u]:
                if not visited[v]:
                    heapq.heappush(heap, (wt, v))

        return total