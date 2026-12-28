class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # mark the range lit by each working bulb
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = cover = run = 0
        for i in range(n):
            cover += diff[i]
            if cover > 0:
                run = 0
            else:
                if run % 3 == 0:  # 1st, 4th, 7th... dark position
                    ans += 1
                run += 1
        return ans