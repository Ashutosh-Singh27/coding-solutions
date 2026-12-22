# FLOW017 - Rating 520

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Second Largest

Three numbers **A**, **B** and **C** are the inputs. Write a program to find second largest among them.

 **Note:** Duplicates are handled naturally — if two numbers are equal and largest, the second largest is that same value (as in the median definition).

### Input Format

The first line contains an integer **T**, the total number of testcases. Then **T** lines follow, each line contains three integers **A**, **B** and **C**.

### Output Format

For each test case, display the second largest among **A**, **B** and **C**, in a new line.

### Constraints
- 1 **≤** **T** **≤** 1000
- 1 **≤** **A,B,C** **≤** 1000000
### Sample 1:
Input
Output
```
3 
120 11 400
10213 312 10
10 3 450
```
```
120
312
10
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T18:00:43.664Z  

```py
# cook your dish here
t = int(input())
for _ in range(t):
    nums = sorted(map(int, input().split()))
    print(nums[1])
```

---

[View on CodeChef](https://www.codechef.com/problems/FLOW017)