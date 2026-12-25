# Nth Term of Product Sequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer **n** and an array **arr[]** of size **k,** representing the first k terms of a sequence, find the term **F(n)**. Each subsequent term is defined as the product of the previous k terms.

The sequence is defined as follows:

- F(i) = arr[i], for 0 ≤ i < k.
- F(i) = F(i - 1) × F(i - 2) ×... × F(i - k), for i ≥ k.

Here, F(i) represents the term at index i. Since the answer can be very large, return it modulo 109 + 7.

 **Note:** The sequence follows zero-based indexing.

### Examples:
```
Input: n = 5, arr[] = [1, 2]
Output: 32
Explanation: Each term is the product of the previous two terms. The sequence is [1, 2, 2, 4, 8, 32]. Therefore, F5 = 32.
``` ```
Input: n = 5, arr[] = [1, 2, 3]
Output: 648
Explanation: Each term is the product of the previous three terms. The sequence is [1, 2, 3, 6, 36, 648]. Therefore, F5 = 648.
``` ```
Input: n = 7, arr[] = [2, 3]
Output: 408146688
Explanation: The sequence is [2, 3, 6, 18, 108, 1944, 209952, 408146688]. Therefore, F7 = 408146688.
```

## Solution

**Language:** Python  
**Runtime:** 0.17 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T17:58:30.079Z  

```py
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        M = 10**9 + 7
        k = len(arr)
        f = [x % M for x in arr]

        if n < k:
            return f[n]
        if 0 in f:          # every later term becomes 0
            return 0

        prod = 1
        for x in f:
            prod = prod * x % M
        f.append(prod)      # F(k)

        for i in range(k + 1, n + 1):
            f.append(f[i-1] * f[i-1] % M * pow(f[i-k-1], -1, M) % M)

        return f[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/nth-term-in-product-of-previous-k-terms-series/1)