class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        MOD = 10**9 + 7
        memo = {}

        def dfs(node):
            if node == v:
                return 1
            if node in memo:
                return memo[node]
            total = 0
            for nxt in adj[node]:
                total = (total + dfs(nxt)) % MOD
            memo[node] = total
            return total

        return dfs(u)