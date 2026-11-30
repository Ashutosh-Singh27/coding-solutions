# cook your dish here
t = int(input())
for _ in range(t):
    s, x, y, z = map(int, input().split())
    free = s - x - y
    if z <= free:
        print(0)
    elif z <= free + max(x, y):
        print(1)
    else:
        print(2)