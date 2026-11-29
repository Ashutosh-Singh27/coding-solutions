# cook your dish here
import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        w, x, y, z = map(int, data[idx:idx + 4])
        idx += 4
        sums = {x, y, z, x + y, x + z, y + z, x + y + z}
        out.append("YES" if w in sums else "NO")
    print("\n".join(out))

main()