from collections import deque, defaultdict, Counter
# import math
# import bisect
# import heapq

import sys
# sys.setrecursionlimit(200000)

def inlist(file=None):
    return list(map(int,input().split()))
def inint(file=None):
    return int(input().strip())
def stlist(file=None):
    return list(map(str,input().split()))

def main():
    # Input from file :
    # filename = 'cownomics'
    # fin = open(filename + '.in','r')
    # fout = open(filename +'.out','w')
    # global input
    # input = fin.readline
    # print = lambda x: fout.write(str(x) + '\n')

    # Solution.
    n = inint()
    li = []
    for _ in range(n):
        cur = stlist()
        cur.reverse()
        li.append(cur)
    li.sort()
    cnt = sum(1 for i in li if i[1]=='L')
    mi = cnt
    prev = -1
    for i in range(len(li)):
        if i[1]=='G' :
            cnt -= 1
        el:
            cnt += 1
        mi = min(cnt,mi)
    print(mi)


    

"""
    for x in range(-1,z+1):
        mi = min(mi,count(x,l,g))  
    print(mi) 
"""
    # REALLY NEAT OPTIMIZATION...
"""
    mi,x,c = n,-1,0
    c = len(g)
    while x<z+1:
        if x in g:
            c -= g[x]
        if x-1 in l:
            c += l[x-1]
        mi = min(mi,c)
        # optimize more, values in l/g can be upto 1e9
        # calculate step, move x += step-1 at once
        x += 1
    print(mi)
"""


def count(x,l,g):
    cnt = 0
    cnt += sum(1 for i in l if i<x)
    cnt += sum(1 for i in g if i>x)
    return cnt

if __name__ == "__main__":
    main()
