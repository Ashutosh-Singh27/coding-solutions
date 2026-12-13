# cook your dish here
t = int(input())
for _ in range(t):
    n, x, p = map(int, input().split())
    print("PASS" if 4 * x - n >= p else "FAIL")