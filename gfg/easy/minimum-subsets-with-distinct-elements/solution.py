from collections import Counter

class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        return max(Counter(arr).values())