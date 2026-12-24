from collections import deque

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        dq = deque()  # indices, values in decreasing order
        left = total = best = 0

        for right, x in enumerate(arr):
            total += x
            while dq and arr[dq[-1]] <= x:
                dq.pop()
            dq.append(right)

            # shrink while the cost exceeds k
            while arr[dq[0]] * (right - left + 1) - total > k:
                total -= arr[left]
                if dq[0] == left:
                    dq.popleft()
                left += 1

            best = max(best, right - left + 1)

        return best