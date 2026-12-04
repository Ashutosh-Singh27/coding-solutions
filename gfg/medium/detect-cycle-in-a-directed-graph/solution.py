class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        state = [0] * V  # 0 = unvisited, 1 = in current path, 2 = done

        for start in range(V):
            if state[start] != 0:
                continue
            stack = [(start, 0)]
            state[start] = 1
            while stack:
                node, idx = stack.pop()
                if idx < len(adj[node]):
                    stack.append((node, idx + 1))
                    nxt = adj[node][idx]
                    if state[nxt] == 1:
                        return True
                    if state[nxt] == 0:
                        state[nxt] = 1
                        stack.append((nxt, 0))
                else:
                    state[node] = 2
        return False