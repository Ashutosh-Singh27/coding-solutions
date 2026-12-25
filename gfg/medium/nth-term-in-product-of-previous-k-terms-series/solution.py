class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        M = 10**9 + 7
        k = len(arr)
        f = [x % M for x in arr]

        if n < k:
            return f[n]
        if 0 in f:          # every later term becomes 0
            return 0

        prod = 1
        for x in f:
            prod = prod * x % M
        f.append(prod)      # F(k)

        for i in range(k + 1, n + 1):
            f.append(f[i-1] * f[i-1] % M * pow(f[i-k-1], -1, M) % M)

        return f[n]