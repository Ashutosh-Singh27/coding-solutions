class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        result = [presum[0]]

        for i in range(1, len(presum)):
            result.append(presum[i] - presum[i - 1])

        return result