import sys

grid = sys.stdin.read().splitlines()

N = len(grid)

def helper(start, offset, seq):
    M = len(seq)

    while start < M and seq[start] == '?':
        start += offset

    if (start >= M):
        return True 
    
    ch = seq[start]

    for i in range(1, M):
        dx = start + i*offset
        if (dx >= M):
            break

        if seq[dx] != ch and seq[dx] != '?':
            return False 

    return True

def minOps(seq):
    for offset in range(1, len(seq)+1):
        valid = True 

        for start in range(0, offset):
            if not helper(start, offset, seq):
                valid = False
                break

        if valid:
            return offset

    return len(seq)
     

cnt = 0
for i in range(N):
    seq = grid[i]
    cnt += minOps(seq)
            
# part 1
print(cnt)

seq = "".join(grid)

# part 2
print(minOps(seq))