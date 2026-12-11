# Subsequence After One Replacement

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose  **at most**  one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

 

Original
Python3
 **Example 1:** 

 **Input:**  s = "cat", t = "chat"

 **Output:**  true

 **Explanation:** 

- Replace s[1] from 'a' to 'h'. The resulting string is "cht".
- "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

 **Example 2:** 

 **Input:**  s = "plane", t = "apple"

 **Output:**  false

 **Explanation:** 

- The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
- Even after replacing any one character in s, it is impossible to make s a subsequence of t.

 

 **Constraints:** 

- 1 <= s.length, t.length <= 105
- s and t consist only of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 263 ms (beats 51.10%)  
**Memory:** 27.8 MB (beats 21.17%)  
**Submitted:** 2026-12-11T16:45:29.368Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement/)