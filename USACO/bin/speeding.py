file = 'speeding.in'
out = 'speeding.out'

def inlist(file):
	return list(map(int, file.readline().split()))
def inint(file):
	return int(file.readline().strip())
def stlist(file):
	return list(map(str,file.readline().strip()))

def main():
    with open('speeding.in', 'r') as fin:
        n,m = inlist(fin)
        road = [inlist(fin) for _ in range(n)]
        journey = [inlist(fin) for _ in range(m)]

    lane = [0]*100
    x = 0
    for i in road:
        for _ in range(i[0]):
            lane[x] = i[1]
            x += 1
    top = [0]*100
    x = 0
    for i in journey:
        for _ in range(i[0]):
            top[x] = i[1]
            x += 1

    result = []

    m = 0
    for i in range(100):
        m = max(m,top[i]-lane[i])
         

    with open('speeding.out', 'w') as fout:
        fout.write(f"{m}" + '\n')

if __name__ == "__main__":
    main()