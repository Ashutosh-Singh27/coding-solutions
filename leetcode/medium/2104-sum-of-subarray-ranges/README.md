# Sum of Subarray Ranges

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`. The **range** of a subarray of `nums` is the difference between the largest and smallest element in the subarray.

Return *the **sum of all** subarray ranges of* `nums` *.* 

A subarray is a contiguous **non-empty** sequence of elements within an array.

 

Original
C++
 **Example 1:** 

```
Input: nums = [1,2,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.
```

 **Example 2:** 

```
Input: nums = [1,3,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0
[3], range = 3 - 3 = 0
[3], range = 3 - 3 = 0
[1,3], range = 3 - 1 = 2
[3,3], range = 3 - 3 = 0
[1,3,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.

```

 **Example 3:** 

```
Input: nums = [4,-2,-3,4,1]
Output: 59
Explanation: The sum of all subarray ranges of nums is 59.

```

 

 **Constraints:** 

- `1 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

 

 **Follow-up:** Could you find a solution with `O(n)` time complexity?

## Solution

**Language:** C++  
**Runtime:** 5 ms (beats 56.77%)  
**Memory:** 15.8 MB (beats 27.80%)  
**Submitted:** 2026-12-20T18:21:18.380Z  

```cpp
class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        int n = nums.size();
        return sumMax(nums, n) - sumMin(nums, n);
    }

private:
    long long sumMax(vector<int>& a, int n) {
        vector<int> L(n), R(n);
        stack<int> st;
        for (int i = 0; i < n; i++) {          // previous >= element
            while (!st.empty() && a[st.top()] < a[i]) st.pop();
            L[i] = st.empty() ? -1 : st.top();
            st.push(i);
        }
        st = stack<int>();
        for (int i = n - 1; i >= 0; i--) {     // next > element
            while (!st.empty() && a[st.top()] <= a[i]) st.pop();
            R[i] = st.empty() ? n : st.top();
            st.push(i);
        }
        long long s = 0;
        for (int i = 0; i < n; i++)
            s += (long long)a[i] * (i - L[i]) * (R[i] - i);
        return s;
    }

    long long sumMin(vector<int>& a, int n) {
        vector<int> L(n), R(n);
        stack<int> st;
        for (int i = 0; i < n; i++) {          // previous <= element
            while (!st.empty() && a[st.top()] > a[i]) st.pop();
            L[i] = st.empty() ? -1 : st.top();
            st.push(i);
        }
        st = stack<int>();
        for (int i = n - 1; i >= 0; i--) {     // next < element
            while (!st.empty() && a[st.top()] >= a[i]) st.pop();
            R[i] = st.empty() ? n : st.top();
            st.push(i);
        }
        long long s = 0;
        for (int i = 0; i < n; i++)
            s += (long long)a[i] * (i - L[i]) * (R[i] - i);
        return s;
    }
};
```

---

[View on LeetCode](https://leetcode.com/problems/sum-of-subarray-ranges/)