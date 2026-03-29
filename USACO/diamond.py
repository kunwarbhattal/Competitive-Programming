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
    filename = 'diamond'
    fin = open(filename + '.in','r')
    fout = open(filename +'.out','w')
    global input
    
    input = fin.readline
    print = lambda x: fout.write(str(x) + '\n')

    n,k = inlist()
    li  = []
    for _ in range(n):
        li.append(inint())
    cnt = 0
    for i in range(n):
        c = 0
        for j in range(n):
            # these two gave wrong answer, but with minimal changes to code,
            # we can get accepted:
            # if j==i: continue
            # if abs(li[i]-li[j])<=k:
            if 0<=li[i]-li[j]<=k:
                # we are effectively making li[i] the largest in any group.
                # we don't want any two diffs between <=k, 
                # we want diff btw max,min <= k
                # eg, 1,2, 3, 6 with k=3
                # first approach gives 1-6 all for when li[i]==3
                # second doesn't do that, it only give groups with max dif <= k
                c += 1
        cnt = max(cnt,c)
    print(cnt)

if __name__ == "__main__":
    main()
