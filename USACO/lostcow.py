from collections import deque, defaultdict, Counter
# import math
# import bisect
# import heapq

import sys
input = sys.stdin.readline
# sys.setrecursionlimit(200000)

inp = 'input.in'
out = 'output.out'

def inlist(file=None):
    if file is None:
        return list(map(int,input().split()))
    return list(map(int, file.readline().split()))

def inint(file=None):
    if file is None:
        return int(input().strip())
    return int(file.readline().strip())

def stlist(file):
    if file is None:
        return list(map(str,input().split()))
    return list(map(str,file.readline().strip()))

def main():
    # Input
    inp = 'lostcow.in'
    with open(inp, 'r') as fin:
        x,y = inlist(fin)

    # Solve here
    ans = 0
    t = 1
    ans = 0
    sign = 1
    back = x<y
    while (back and x+sign*t < y) or (not back and x+sign*t>y):
        x += sign * t
        sign = -1 if sign==1 else 1
        ans += abs(t)
        if t==1:
            t = 3
        else:
            t *= 2
    ans += abs(y-x)

    print(ans)
    
    out = 'lostcow.out'
    # Output
    with open(out, 'w') as out:
        out.write(f"{ans}" + '\n')

if __name__ == "__main__":
    main()