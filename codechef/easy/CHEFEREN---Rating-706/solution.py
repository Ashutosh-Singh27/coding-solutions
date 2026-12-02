t = int(input())
for _ in range(t):
    n, a, b = map(int, input().split())
    odd = (n + 1) // 2
    even = n // 2
    print(even * a + odd * b)