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