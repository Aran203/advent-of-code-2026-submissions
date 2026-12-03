import sys

grid = sys.stdin.read().splitlines()

N = len(grid[0])
M = len(grid)

cnt = 0
for i in range(N):
    for j in range(M):
        if grid[i][j] == "#":
            for k in range(j+1, M):
                if grid[i][k] == "#":
                    x = k-j

                    brx, bry = i+x, j 
                    blx, bly = i+x, k 

                    if (brx < N and bry < M and blx < N and bly < M):
                        if (grid[brx][bry] == "#" and grid[blx][bly] == "#"):
                            cnt += 1

# part 1
print(cnt)


for i in range(N):
    for j in range(M):
        if grid[i][j] != "#":
            continue 

        # upper left corner marked
        for di in range(i+1, N):
            for dj in range(j+1, M):
                if grid[di][dj] != "#":
                    continue 

                dx = di-i 
                dy = dj-j
                    
                brx, bry = di+dy, dj-dx 
                blx, bly = i+dy, j-dx

                if (bry >= 0 and bly >= 0 and brx < N and bry < M and blx < N and bly < M):
                    if (grid[brx][bry] == "#" and grid[blx][bly] == "#"):
                        cnt += 1
# part 2              
print(cnt)