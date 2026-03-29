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
    inp = 'blist.in'
    cum_sum = [0]*1001
    with open(inp, 'r') as fin:
        n = inint(fin)
        s,t,b = [0]*n, [0]*n, [0]*n
        for _ in range(n):
            x,y,z = inlist(fin)
            cum_sum[x] += z
            cum_sum[y] -= z
    # Solve here
    for i in range(1,len(cum_sum)):
        cum_sum[i] += cum_sum[i-1] 

    ans = 0
    for i in cum_sum:
        ans = max(i,ans)
    
    out = 'blist.out'
    # Output
    with open(out, 'w') as fout:
        fout.write(f"{ans}" + '\n')

if __name__ == "__main__":
    main()