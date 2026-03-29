from collections import deque, defaultdict, Counter
# import math
# import bisect
# import heapq

import sys
input = sys.stdin.readline
# sys.setrecursionlimit(200000)
sys.stdout.flush()
MOD = 10**9 + 7
INF = float('inf')

ans = []

def inlist():
	return list(map(int,input().split()))
def inint():
	return int(input().strip())
def stlist():
	return list(map(str,input().split()))

def main():
	t = 1
	t = inint()
	for _ in range(t):
		solve()

mod = 676767677
def solve():
	x,y = inlist()
	a = [1]*x + [-1]*y
	sm = x-y
	if sm == 0:
		print(1)
	else:
		print(cnt(sm))
	print(*a)

def cnt(n):
    n = abs(n)
    cnt = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            if i * i == n:
                cnt += 1
            else:
                cnt += 2
        i += 1
    return cnt

def presum(a):
	li=[0]*len(a)
	li[0]=a[0]
	for i in range(1,len(a)):
		li[i]= li[i-1]+a[i]
	return li

def primes(n):
	li = [1]
	if n % 2 == 0:
		li.append(2)
		while n % 2 == 0: n /= 2
	if n % 3 == 0:
		li.append(3)
		while n % 3 == 0: n /= 3
	for i in range(5, int(n**0.5) + 5):
		if n % i == 0:
			li.append(i)
			while n % i == 0: n /= i
	return li

if __name__ == "__main__":
	main()

f"""
print(*li)                 # print list elements space-separated
print(*li, sep='\n')       # print one per line
print(*range(1, n+1))      # print 1..n
print('\n'.join(map(str, li)))
"""