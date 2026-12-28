class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)
        total = 0
        mx, mn = [], []  # stacks of indices

        for i in range(n + 1):
            # arr[j] as maximum
            while mx and (i == n or arr[mx[-1]] < arr[i]):
                j = mx.pop()
                left = mx[-1] if mx else -1
                total += arr[j] * (j - left) * (i - j)

            # arr[j] as minimum
            while mn and (i == n or arr[mn[-1]] > arr[i]):
                j = mn.pop()
                left = mn[-1] if mn else -1
                total -= arr[j] * (j - left) * (i - j)

            mx.append(i)
            mn.append(i)

        return total