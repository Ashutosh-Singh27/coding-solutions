class Solution:
    def minTime(self, times: list[int]) -> int:
        t = sorted(times)
        n = len(t)
        total = 0

        while n > 3:
            a = t[0] + 2 * t[1] + t[n-1]
            b = 2 * t[0] + t[n-2] + t[n-1]
            total += min(a, b)
            n -= 2

        if n == 3:
            total += t[0] + t[1] + t[2]
        elif n == 2:
            total += t[1]
        else:
            total += t[0]

        return total