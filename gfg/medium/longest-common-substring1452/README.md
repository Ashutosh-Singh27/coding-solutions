# Longest Common Substring

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given two strings **s1** and **s2**, find the length of the longest substring that appears in both strings.

 **Note:** The comparison is case-sensitive, meaning uppercase and lowercase characters are considered different (e.g., 'A' ≠ 'a').

 **Examples:** 

```
Input: s1 = "acbc", s2 = "abc"
Output: 2
Explanation: The longest common substring is "bc", which has a length of 2.
``` ```
Input: s1 = "YZ", s2 = "yz"
Output: 0
Explanation: Comparison is case-sensitive, so 'Y' ≠ 'y' and 'Z' ≠ 'z'. Hence, no common substring exists.

``` ```
Input: s1 = "abc", s2 = ""
Output: 0
Explanation: Since the second string is empty, no common substring exists.
```

## Solution

**Language:** Python  
**Runtime:** 11.41 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T18:29:33.243Z  

```py
class Solution:
    def longCommSubstr(self, s1, s2):
        n, m = len(s1), len(s2)
        prev = [0] * (m + 1)
        ans = 0
        for i in range(1, n + 1):
            cur = [0] * (m + 1)
            for j in range(1, m + 1):
                if s1[i - 1] == s2[j - 1]:
                    cur[j] = prev[j - 1] + 1
                    ans = max(ans, cur[j])
            prev = cur
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/longest-common-substring1452/1)