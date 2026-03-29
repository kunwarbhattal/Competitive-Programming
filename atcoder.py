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
	# t = inint()
	for _ in range(t):
		solve()

def solve():
	n = inint()
	c = [[0]*(n) for _ in range(n)]
	for _ in range(n-1):
		cur = inlist()
		for j in range(len(cur)):
			c[_][_+j+1] = cur[j]
	for i in range(n):
		for j in range(i+1,n):
			for k in range(j+1,n):
				if c[i][j]+c[j][k]<c[i][k]:
					print("YES")
					return
	print("NO")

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