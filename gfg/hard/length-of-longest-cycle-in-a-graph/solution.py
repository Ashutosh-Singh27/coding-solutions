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