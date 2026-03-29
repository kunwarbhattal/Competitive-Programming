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
    inp = 'tttt.in'
    li = []
    with open(inp, 'r') as fin:
        for i in range(3):
            li.append(list(fin.readline().strip()))
    ind,team = indiv(li)

    # Output
    out = 'tttt.out'
    with open(out, 'w') as fout:
        print(ind, file=fout)
        print(team, file=fout)

def indivWRONG(li):
    s,t = 0,0
    for i in range(len(li)):
        c = count(li[i])
        if c ==1:
            s += 1
        if c ==2:
            t += 1
    for j in range(3):
        c = count([li[i][j] for i in range(3)])
        if c== 1:
            s += 1
        if c ==2:
            t += 1
    c = count([li[i][i] for i in range(3)])
    if c ==1: 
        s += 1
    if c== 2:
        t += 1
    c = count([li[i][2-i] for i in range(3)])
    if c== 1:
        s += 1
    if c== 2:
        t += 1
    return (s,t)

def indiv(li):
    ind,tea = set(),set()
    for i in range(3):
        c = count(li[i])
        if c==1:
            ind.add(tuple(set(i for i in sorted(li[i]))))
        if c==2:
            tea.add(tuple(set(i for i in sorted(li[i]))))
    for i in range(3):
        l = [li[j][i] for j in range(3)]
        c = count(l)
        if c==1:
            ind.add(tuple(set(i for i in sorted(l))))
        if c==2:
            tea.add(tuple(set(i for i in sorted(l))))
    l = [li[i][2-i] for i in range(3)]
    c = count(l)
    if c==1:
        ind.add(tuple(set(i for i in sorted(l))))
    if c==2:
        tea.add(tuple(set(i for i in sorted(l))))
    l = [li[i][i] for i in range(3)]
    c = count(l)
    if c==1:
        ind.add(tuple(set(i for i in sorted(l))))
    if c==2:
        tea.add(tuple(set(i for i in sorted(l))))
    return len(ind),len(tea)

def count(line):
    s = set(line)
    
    if len(s) == 1:
        # all same → individual win
        return 1
    
    elif len(s) == 2:
        # exactly two different → potential team win
        # ensure both appear (always true if len == 2 in length-3 line)
        return 2
    
    else:
        # all different → no win
        return 0

if __name__ == "__main__":
    main()
