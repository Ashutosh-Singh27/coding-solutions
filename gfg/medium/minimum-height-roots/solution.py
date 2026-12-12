from collections import deque

class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        if n == 1:
            return [0]

        degree = [len(adj[i]) for i in range(n)]
        queue = deque(i for i in range(n) if degree[i] == 1)
        remaining = n

        while remaining > 2:
            size = len(queue)
            remaining -= size
            for _ in range(size):
                leaf = queue.popleft()
                for nei in adj[leaf]:
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        queue.append(nei)

        return list(queue)