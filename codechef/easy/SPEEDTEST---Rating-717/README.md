# SPEEDTEST - Rating 717

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-10T12:36:05.648Z  

```py
# cook your dish here
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    print(abs((x + 9) // 10 - (y + 9) // 10))
```

---

[View on CodeChef](https://www.codechef.com/problems/SPEEDTEST)