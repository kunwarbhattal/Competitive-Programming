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
    inp = 'traffic.in'
    li = []
    with open(inp, 'r') as fin:
        n = inint(fin)
        t = []
        st,en = [],[]
        for _ in range(n):
            s = fin.readline().strip().split(" ")
            t.append(s[0])
            st.append(int(s[1]))
            en.append(int(s[2]))
            
    # Solve here
    l,h = 0,float('inf')
    # Initialized limits to as open space as possible
    for i in range(n-1,-1,-1):
        if t[i]=='none':
            # traffic is not exiting/entering,
            #  hence we restrict the lower limit and upper limits landh 
            l = max(st[i],l)
            h = min(en[i],h)
        elif t[i]=='on':
            # traffic is entering, so both limits shift downward
            # edge case is that lower limit shouldn't go below 0
            l -= en[i]
            h -= st[i]
            l = max(0,l)
        else:
            # traffic is exiting, both limits go up
            l += st[i]
            h += en[i]
    out = 'traffic.out'
    fout = open(out,'w')
    print(f"{l} {h}", file=fout)
    # this was for getting the starting traffic 
    # we had to traverse BACKWARDS to get as restricted answer as possible.

    l,h = 0,float('inf')
    # initialize as openly as possible
    for i in range(n):
        if t[i]=='none':
            l = max(l,st[i])
            h = min(h,en[i]) 
        elif t[i]=='on':
            l += st[i]
            h += en[i]
        else:
            l -= en[i]
            l = max(0,l)
            h -= st[i]
    print(f"{l} {h}", file=fout)
    # traffic limits at the end of highway,
    # we had to traverse FORWARD to check for all the interactions and contraint the limits 
    # as tightly as possible
    
    # # Output
    # with open(out, 'w') as fout:
    #     fout.write(f"{su} {sd}" + '\n')
    #     fout.write(f"{eu} {ed}" + '\n')

if __name__ == "__main__":
    main()
