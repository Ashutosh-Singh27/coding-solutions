class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pre[i] = smallest number of chars of t used to match s[:i] (m+1 if impossible)
        pre = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                for k in range(i + 1, n + 1):
                    pre[k] = m + 1
                break
            j += 1
            pre[i + 1] = j

        # suf[i] = largest start index in t such that s[i:] matches t[start:] (-1 if impossible)
        suf = [0] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                for k in range(i, -1, -1):
                    suf[k] = -1
                break
            suf[i] = j
            j -= 1

        # No replacement needed
        if pre[n] <= m:
            return True

        # Replace s[i] with any letter: it needs one free slot in t between prefix and suffix
        for i in range(n):
            if pre[i] <= m and suf[i + 1] >= 0 and pre[i] < suf[i + 1]:
                return True
        return False