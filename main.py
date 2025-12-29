grid = [
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0]
]

start = (0, 0)
goal = (2, 2)

rows = 3
cols = 3

a = [start]
came = {}
cost = {start: 0}

while a:
    cur = a[0]
    a.remove(cur)

    if cur == goal:
        break

    for d in [(-1,0),(1,0),(0,-1),(0,1)]:
        r = cur[0] + d[0]
        c = cur[1] + d[1]

        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 0:
            nxt = (r, c)
            if nxt not in cost:
                cost[nxt] = cost[cur] + 1
                came[nxt] = cur
                a.append(nxt)

path = [goal]
while path[-1] != start:
    path.append(came[path[-1]])
path.reverse()

for r in range(rows):
    for c in range(cols):
        if (r,c) == start:
            print("S", end=" ")
        elif (r,c) == goal:
            print("G", end=" ")
        elif (r,c) in path:
            print("*", end=" ")
        elif grid[r][c] == 1:
            print("#", end=" ")
        else:
            print(" ", end=" ")
    print()
