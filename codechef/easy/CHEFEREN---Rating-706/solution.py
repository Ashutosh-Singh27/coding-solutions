# cook your dish here
t = int(input())
for _ in range(t):
    n, a, b = map(int, input().split())
    print(((n + 1) // 2) * a + (n // 2) * b)