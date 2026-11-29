# Minimum Edges Between Two Vertices

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an undirected graph represented by an adjacency list  **adj[][]** and two vertices  **u**  and  **v**, find the minimum number of edges in a path from vertex u to vertex v.

If no path exists between the two vertices, return -1.

 **Examples:** 

```
Input: adj[][] = [[1], [0, 2], [1, 3], [2, 4, 5], [3, 5], [4, 3]], u = 2, v = 5

Output: 2
Explanation: The path between vertex 2 and vertex 5: 2 -> 3 -> 5, has 2 edges.

```

```
Input: adj[][] = [[2, 3], [2], [1, 0], [0], [5], [4]], u = 1, v = 5

Output: -1
Explanation: There is no path between the two vertices.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T16:18:59.731Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-number-of-edges-between-two-vertices/1)