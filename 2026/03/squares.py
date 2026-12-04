grid = []

with open('input.txt') as f:
    for l in f:
        grid.append([])
        for c in l.strip():
            grid[-1].append(c)

m = len(grid)
n = len(grid[0])

def square_checker(x, y, dist):
    if x+dist >= n or y+dist >= m:
        return False
    if grid[x+dist][y] == '#' and grid[x][y+dist] == '#' and grid[x+dist][y+dist] == '#':
        return True

    return False

def rot_checker(x, y):
    curr_tot = 0
    md = min(abs(m-x), abs(n-y))
    for i in range(md):
        curr_tot += flatter(x, y, i)

    return curr_tot

def flatter(x, y, d):
    count = 0
    flat = []
    for i in range(d):
        flat.append(grid[x][y+i])
    for i in range(d):
        flat.append(grid[x+i][y+d])
    for i in range(d):
        flat.append(grid[x+d][y+d-i])
    for i in range(d):
        flat.append(grid[x+d-i][y])

    for i in range(d):
        corners = []
        for j in range(4):
            if i+(j*d) >= len(flat):
                continue
            corners.append(1 if flat[i+(j*d)] == '#' else 0)
        count += 1 if all(corners) else 0
    return count

# Part 1
tot1 = 0

for r in range(len(grid)):
    for c in range(len(grid[0])):
        if grid[r][c] == '#':
            curr = c+1
            while curr < n:
                tot1 += 1 if square_checker(r, c, curr-c) else 0
                curr += 1

# Part 2
tot2 = 0
for r in range(len(grid)):
    for c in range(len(grid[0])):
        tot2 += rot_checker(r, c)

print(tot1)
print(tot2)
