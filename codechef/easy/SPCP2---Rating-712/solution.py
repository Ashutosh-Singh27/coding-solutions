# cook your dish here
import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        x = int(data[1 + 2 * i])
        n = int(data[2 + 2 * i])
        need = (n + 99) // 100
        out.append(str(max(0, need - x)))
    print("\n".join(out))

main()