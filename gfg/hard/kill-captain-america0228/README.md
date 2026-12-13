# Reachable Rooms

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a directed graph with  **n**  rooms and unidirectional gates represented by a 2D array  **gates[][]**, where each gate connects one room to another, find the number of rooms that are reachable from all other rooms.

A room is considered  **reachable**  from another room if there exists a direct gate or a path consisting of one or more gates connecting them.

Return the total number of rooms that can be reached from every other room.

 **Examples:** 

```
Input: n = 5, gates[][] = [[1, 2], [2, 3], [3, 4], [4, 3], [5, 4]]
Output: 2
Explanation: Vertices 3 and 4 are reachable from all rooms.
 
Rooms 3 and 4 form a cycle, so each of them is reachable from the other. Also, rooms 1, 2, and 5 can reach this group of rooms. 
```

```
Input: n = 2, gates[][] = [[1, 2]]
Output: 1
Explanation: There is a directed gate from room 1 to room 2. Therefore, room 2 is reachable from every other room, whereas room 1 is not reachable from room 2. Hence, the answer is 1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-13T18:38:42.517Z  

```py
class Solution:
    def reachableRooms(self, n, gates):
        g = [[] for _ in range(n + 1)]
        rg = [[] for _ in range(n + 1)]
        for a, b in gates:
            g[a].append(b)
            rg[b].append(a)

        vis = [False] * (n + 1)
        cand = 1
        for s in range(1, n + 1):
            if vis[s]:
                continue
            vis[s] = True
            st = [(s, 0)]
            while st:
                u, i = st.pop()
                if i < len(rg[u]):
                    st.append((u, i + 1))
                    v = rg[u][i]
                    if not vis[v]:
                        vis[v] = True
                        st.append((v, 0))
                else:
                    cand = u

        def reach(G):
            seen = [False] * (n + 1)
            seen[cand] = True
            st = [cand]
            while st:
                u = st.pop()
                for v in G[u]:
                    if not seen[v]:
                        seen[v] = True
                        st.append(v)
            return seen

        if not all(reach(rg)[1:]):
            return 0
        return sum(reach(g)[1:])
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/kill-captain-america0228/1)