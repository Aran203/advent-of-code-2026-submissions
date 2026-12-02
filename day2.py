program = input()
colors = "roygbv"

dist = 0
cur = 'r'

def helper(cur, next, colors):
    j = colors.find(next)
    i = colors.find(cur)

    if (j == i):
        return 6
    elif (j > i):
        return j - i 
    
    return j - i + 6


for instruction in program:
    dist += helper(cur, instruction, colors)
    cur = instruction

# part 1
print(dist)

cnter = {}
maxDist = 0

for instruction in program:
    cnter[instruction] = cnter.get(instruction, 0) + 1

for k, v in cnter.items():
    maxDist += (v - 1) * 6

cur = 'r'
used = set()
start = True

while len(used) != len(cnter) - 1:
    if not start:
        used.add(cur)

    start = False
    options = [(helper(cur, target, colors), target) for target in cnter.keys() if target not in used]
    options.sort(reverse = True)
    next = options[0][1]

    maxDist += helper(cur, next, colors)
    used.add(cur)
    cur = next

# part 2
print(maxDist)