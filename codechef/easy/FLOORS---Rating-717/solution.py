# cook your dish here
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    print(abs((x + 9) // 10 - (y + 9) // 10))