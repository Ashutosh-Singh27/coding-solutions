# Longest Arithmetic Sequence After Changing At Most One Element

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`.

A subarray is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

 

Original
Python3
 **Example 1:** 

 **Input:** nums = [9,7,5,10,1]

 **Output:** 5

 **Explanation:** 

- Replace `nums[3] = 10` with 3. The array becomes `[9, 7, 5, 3, 1]`.
- Select the subarray `[ **9, 7, 5, 3, 1** ]`, which is arithmetic because consecutive elements have a common difference of -2.

 **Example 2:** 

 **Input:** nums = [1,2,6,7]

 **Output:** 3

 **Explanation:** 

- Replace `nums[0] = 1` with -2. The array becomes `[-2, 2, 6, 7]`.
- Select the subarray `[ **-2, 2, 6**, 7]`, which is arithmetic because consecutive elements have a common difference of 4.

 

 **Constraints:** 

- `4 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Solution

**Language:** Python  
**Runtime:** 874 ms (beats 37.87%)  
**Memory:** 38.5 MB (beats 35.50%)  
**Submitted:** 2026-12-17T16:26:42.790Z  

```py
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        left = [1] * n
        right = [1] * n
        left[1] = right[n - 2] = 2
        for i in range(2, n):
            left[i] = left[i - 1] + 1 if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] else 2
        for i in range(n - 3, -1, -1):
            right[i] = right[i + 1] + 1 if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1] else 2
        ans = min(n, max(left) + 1)
        for i in range(1, n - 1):
            total = nums[i + 1] - nums[i - 1]
            if total % 2:
                continue
            d = total // 2
            a = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
            b = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
            ans = max(ans, a + b + 1)
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)