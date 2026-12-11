import math

data = []
grid = {}

with open("input.txt", "r") as f:
    for i in f:
        data.append(i.strip())

for i in data:
    id, connected = i.strip().split("-")
    if "," in connected:
        lights = connected.split(",")
    else:
        lights = [connected]

    if id not in grid:
        grid[id] = set(lights)
    
    if id not in grid:
        grid[id] = set()

    for x in lights:
        if x not in grid:
            grid[x] = set()

        grid[id].add(x)
        grid[x].add(id)

part2_grid = {i: neighbours.copy() for i, neighbours in grid.items()}

size = int(math.sqrt(len(grid)))
corners = []
edges = []
internals = []

for i in grid:
    if len(grid[i]) == 2:
        corners.append(i)
    elif len(grid[i]) == 3:
        edges.append(i)
    else:
        internals.append(i)

while len(grid) > 1:
    for i in grid.copy():
        if len(grid[i]) < 4:
            grid.pop(i)

    for i in grid:
        for x in grid[i].copy():
            if x not in grid:
                grid[i].discard(x)

for i in grid:
    print(f"Part 1: {i}")

#print(corners)
#1254, 1635, 857, 756
#coordinates = {}
# coordinates[corners[0]] = (0,0)
# coordinates[corners[1]] = (size-1,0)
# coordinates[corners[2]] = (0, size-1)
# coordinates[corners[3]] = (size-1, size-1)

def bfs(start):
    distances = {start: 0}
    queue = [start]
    while queue:
        current = queue.pop(0)
        for neighbour in part2_grid[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)
    return distances

d1 = bfs("1254")
d2 = bfs("1635")
d3 = bfs("857")
a = d1["2026"]
b = d2["2026"]
c = d3["2026"]

p1 = (d1["1"] - d2["1"] + 40) // 2, (d1["1"] - d3["1"] + 40) // 2
p2 = (d1["2"] - d2["2"] + 40) // 2, (d1["2"] - d3["2"] + 40) // 2
p3 = (d1["3"] - d2["3"] + 40) // 2, (d1["3"] - d3["3"] + 40) // 2

offset_x = 47 + p1[0]
offset_y = 30 + p1[1]

x = (a - b + 40) // 2
y = (a - c + 40) // 2

X = offset_x - x
Y = offset_y - y
print(f"Part 2: {X},{Y}")
