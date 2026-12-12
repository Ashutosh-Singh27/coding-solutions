# cook your dish here
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    ab = 1500 - 6 * x - 4 * y
    ba = 1500 - 2 * x - 6 * y
    print(max(ab, ba))