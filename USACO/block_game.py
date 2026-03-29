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
    inp = 'blocks.in'
    freq = [0]*26
    with open(inp, 'r') as fin:
        n = inint(fin)
        for _ in range(n):
            st = fin.readline().strip().split(" ")
            c1 = Counter(st[0])
            c2 = Counter(st[1])
            for i in "abcdefghijklmnopqrstuvwxyz":
                freq[ord(i)-ord('a')] += max(c1[i],c2[i])

    # Output
    out = 'blocks.out'
    with open(out, 'w') as fout:
        for i in freq:
            print(i,file=fout)

if __name__ == "__main__":
    main()
