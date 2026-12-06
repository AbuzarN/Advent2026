class Light:
    def __init__(self, id):
        self.id = id
        self.connections = []

lights = []
lightMap = {}
grid = [[0 for _ in range(3)] for _ in range(3)]

def connect(l1, l2):
    if l1 not in lightMap:
        lightMap[l1] = Light(l1)
        lights.append(l1)

    if l2 not in lightMap:
        lightMap[l2] = Light(l2)
        lights.append(l2)

    if l2 not in lightMap[l1].connections:
        lightMap[l1].connections.append(l2)

    if l1 not in lightMap[l2].connections:
        lightMap[l2].connections.append(l1)
    
def disconnect(l1, l2):
    lightMap[l1].connections.remove(l2)
    if len(lightMap[l1].connections) == 0:
        del lightMap[l1]
        lights.remove(l1)

    lightMap[l2].connections.remove(l1)
    if len(lightMap[l2].connections) == 0:
        del lightMap[l2]
        lights.remove(l2)
    return

def findXaway(start, distance):
    visited = {start}
    queue = [(start, 0)]
    result = []
    index = 0

    while index < len(queue):
        current, d = queue[index]
        index += 1

        if d > 0 and len(lightMap[current].connections) == 4:
            result.append(current)

        if d == distance:
            continue

        for neighbor in lightMap[current].connections:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, d + 1))

    return result

def findCorner():
    res = -1
    for i in lights:
        if len(lightMap[i].connections) == 2:
            res = i
            break
    return res

def straightNext(prev, cur):
    prevNeighbors = set(lightMap[prev].connections)
    for n in lightMap[cur].connections:
        if n == prev:
            continue
        if prevNeighbors & set(lightMap[n].connections) == {cur}:
            return n
    return None


def removeEdge(p, l, x):
    if p not in lightMap:
        return None

    candidates = []
    for neighbor in lightMap[p].connections:
        path = [p, neighbor]
        prev, cur = p, neighbor
        while (nxt := straightNext(prev, cur)) is not None:
            path.append(nxt)
            prev, cur = cur, nxt
        candidates.append(path)

    edges = next((path for path in candidates if len(path) - 1 == l), None)
    if edges is None:
        print("No matching edge:", [len(path) - 1 for path in candidates])
        return None

    print("Removing:", edges)
    y = 0
    for light in edges[:0:-1]:
        grid[x][y] = light
        y+=1
        for neighbor in lightMap[light].connections[:]:
            disconnect(light, neighbor)
    grid[x][y] = p

    if p not in lightMap or len(lightMap[p].connections) == 0:
        return None  
    nextCorner = lightMap[p].connections[0]
    disconnect(p, nextCorner)  

    return nextCorner
    

with open("t1.txt", "r") as file:
    lines = file.read().splitlines()
    for line in lines:
        connection = line.split( "-")
        #print(connection[0])
        connected = connection[1].split(",")
        #print(connected)
        for i in connected:
            connect(connection[0], i)
            
l = 0
start = findCorner()
p = start
explored = {}
explored[p] = True
traversedOrder = [p]
while l == 0 or len(lightMap[p].connections) != 2:
    found = False
    for i in lightMap[p].connections:
        if i not in explored and len(lightMap[i].connections) < 4 and not found:
            explored[i] = True
            p = i
            l += 1
            traversedOrder.append(p) 
            found = True

#print(traversedOrder)
p1 = traversedOrder[len(traversedOrder) // 2]
for i in range(2):
    d = 0
    traversedOrder = traversedOrder[-1:]
    while d < l:
        found = False
        for i in lightMap[p].connections:
                if i not in explored and len(lightMap[i].connections) < 4 and not found:
                    explored[i] = True
                    p = i
                    d += 1
                    traversedOrder.append(p) 
                    found = True


#print(traversedOrder)
p2 = traversedOrder[-(-l // 2)]
#print(p1)
#print(p2)
#print(l+1)
#print(lightMap[p1].connections)
#print(lightMap[p2].connections)


#firstTraverse = findXaway(p1, l//2)
#secondTraverse = findXaway(p2, l//2)


#print(firstTraverse)
#print(secondTraverse)


#print(list(set(firstTraverse) & set (secondTraverse)))


#PT2

def transform(x, y):
    return 60 - x, y + 26


print(start)

start = findCorner()
p = start
for x in range (l+1):
    p = removeEdge(p, l, x)

print(grid)

find = ['1', '2', '3', '2026']
find = ['1', '2', '3', '7']

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] in find:
            print(str(grid[i][j]) + " i: " + str(i) + " j:" + str(j))

#39,40

from collections import deque

# Build the graph (strip IDs to be safe)
adj = {}
with open("input.txt") as f:
    for line in f.read().splitlines():
        if not line.strip():
            continue
        src, rest = line.split("-")
        src = src.strip()
        for dst in rest.split(","):
            dst = dst.strip()
            adj.setdefault(src, set()).add(dst)
            adj.setdefault(dst, set()).add(src)

print("lights:", len(adj))

def bfs(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        for n in adj[cur]:
            if n not in dist:
                dist[n] = dist[cur] + 1
                q.append(n)
    return dist

anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
target = '2026'

d = {k: bfs(k) for k in anchors}

# Sanity check: anchor-to-anchor graph distance must equal Manhattan distance
for a in anchors:
    for b in anchors:
        if a < b:
            (ax, ay), (bx, by) = anchors[a], anchors[b]
            print(f"{a}-{b}: graph={d[a][b]}  manhattan={abs(ax-bx)+abs(ay-by)}")

tdist = {k: d[k][target] for k in anchors}
print("distances to", target, ":", tdist)

# 41x41 grid placed somewhere containing all anchors; search a generous box
matches = [
    (x, y)
    for x in range(-50, 150) for y in range(-50, 150)
    if all(abs(x - ax) + abs(y - ay) == tdist[k] for k, (ax, ay) in anchors.items())
]
print("candidates:", matches)

corners = [n for n in adj if len(adj[n]) == 2]
print("corners:", corners)
dc = {c: bfs(c) for c in corners}

def manh(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])

results = set()
# Try every placement of the 41x41 box (side = 40 steps)
for a in range(-50, 150):
    for b in range(-50, 150):
        box = [(a, b), (a + 40, b), (a, b + 40), (a + 40, b + 40)]

        # Each graph corner must match exactly one box corner by its anchor distances
        assign = {}
        for c in corners:
            m = [bc for bc in box
                 if all(manh(bc, pos) == dc[c][k] for k, pos in anchors.items())]
            if len(m) != 1:
                break
            assign[c] = m[0]
        else:
            if len(set(assign.values())) != 4:
                continue
            # Keep only candidates that also match distances to the corners
            for cand in matches:
                if all(manh(cand, assign[c]) == dc[c][target] for c in corners):
                    results.add((cand, (a, b)))

print("answer candidates (position, box origin):", results)