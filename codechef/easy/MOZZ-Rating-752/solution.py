# cook your dish here
for _ in range(int(input())):
    x, s, r = map(int, input().split())
    sticks = x + r // 30
    print((sticks + s - 1) // s)