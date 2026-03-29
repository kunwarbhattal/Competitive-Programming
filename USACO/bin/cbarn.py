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
    inp = 'cbarn.in'
    with open(inp, 'r') as fin:
        n = inint(fin)
        li = []
        for _ in range(n):
           li.append(inint(fin))
        li.extend(li)
    # Solve here
    
    m = float('inf')
    for i in range(n):
        win = getWin(li,i,n)
        m = min(win,m)

    # Output
    out = 'cbarn.out'
    with open(out, 'w') as fout:
        fout.write(f"{m}\n")

def getWin(li,i,n):
    s = 0
    x = 0
    for idx in range(i,i+n):
        s += x*li[idx]
        x += 1
    return s

if __name__ == "__main__":
    main()
