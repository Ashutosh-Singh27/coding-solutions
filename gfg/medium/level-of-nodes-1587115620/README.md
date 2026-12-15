# Level of Node

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected acyclic graph with  **V**  vertices numbered from  **0**  to  **V - 1**, represented by an adjacency list  **adj[][]**, and an integer  **x**, find the level of vertex x.

The level of a vertex is the minimum number of edges required to reach it from vertex  **0**.

Return -1 if vertex x is not reachable from vertex 0.

 **Examples:** 

```
Input: adj[][] = [[1, 2], [0, 3], [0, 4], [1], [2]], x = 4
 
Output: 2
Explanation: The path from vertex 0 to vertex 4 is 0 -> 2 -> 4, which contains 2 edges. Therefore, the level of vertex 4 is 2.

```

```
Input: adj[][] = [[1, 2], [0, 3], [0, 5], [1], [6], [2], [4]], x = 4
 
Output: -1
Explanation: Vertex 4 is not connected to vertex 0. Therefore, vertex 4 cannot be reached from vertex 0, so the answer is -1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T16:31:57.152Z  

```py
from collections import deque

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        n = len(adj)
        visited = [False] * n
        q = deque([(0, 0)])
        visited[0] = True

        while q:
            node, level = q.popleft()
            if node == x:
                return level
            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    q.append((nei, level + 1))

        return -1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/level-of-nodes-1587115620/1)