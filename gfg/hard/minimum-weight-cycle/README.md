# Minimum Weight Cycle

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an undirected and weighted graph represented by an adjacency list  **adj[][][]**, where adj[u] contains pairs [v, w] representing an edge between vertices  **u**  and  **v**  with weight  **w**.

Find the minimum weight cycle in the graph and return its total weight.

 **Note:** The graph is guaranteed to contain at least one cycle.

 **Examples:** 

```
Input: adj[][][] = [[[1, 2], [4, 3]], [[0, 2], [2, 2], [3, 1], [4, 1]], [[1, 2], [3, 4]], [[1, 1], [2, 4]], [[1, 1], [0, 3]]]

Output: 6
Explanation: 

Minimum-weighted cycle is  0 -> 1 -> 4 -> 0 with a total weight of 6(2 + 1 + 3).
```

```
Input: adj[][][] = [[[1, 3], [4, 1]], [[0, 3], [2, 2], [4, 2], [3, 1]], [[1, 2], [3, 3]], [[1, 1], [4, 2], [2, 3]], [[0, 1], [1, 2], [3, 2]]]

Output: 5
Explanation: 

Minimum-weighted cycle is  1 -> 3 -> 4 -> 1 with a total weight of 5(1 + 2 + 2).

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T13:14:20.875Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-weight-cycle/1)