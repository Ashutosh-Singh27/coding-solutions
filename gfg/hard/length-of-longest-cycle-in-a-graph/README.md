# Longest Cycle in Special Graph

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a directed special graph where each vertex has at most one outgoing edge, find the length of the longest cycle in the graph.  The graph is given as adjacency list  **adj[][]**.

Return -1 if the graph contains no cycle.

 **Examples:** 

```
Input: adj[][] = [[5], [0], [4], [1], [6], [6], [3]]

Output: 5
Explanation: The longest cycle in the graph is: 0 -> 5 -> 6 -> 3 -> 1 -> 0.The cycle contains 5 distinct vertices, so its length is 5.
```

```
Input: adj[][] = [[1], [2], [3], [0], [1], [4], [2], [6]]

Output: 4
Explanation: The longest cycle in the graph is: 0 -> 1 -> 2 -> 3 -> 0. Therefore, the longest cycle has length 4.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-13T18:30:36.142Z  

```py
class Solution:
    def longestCycle(self, adj):
        n = len(adj)
        walk = [0] * n
        step = [0] * n
        ans = -1

        for s in range(n):
            if walk[s]:
                continue
            u, cnt = s, 0
            while True:
                if walk[u]:
                    if walk[u] == s + 1:
                        ans = max(ans, cnt - step[u])
                    break
                walk[u] = s + 1
                step[u] = cnt
                cnt += 1
                if not adj[u]:
                    break
                u = adj[u][0]
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/length-of-longest-cycle-in-a-graph/1)