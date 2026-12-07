
def obscured_airfield(input_path):
    connections = {}

    with open(input_path, "r") as file:
        for line in file:
            dash = line.index('-')
            node = line[:dash]
            conns = line[dash + 1:].split(',')
            for conn in conns:
                conn = conn.strip()
                if node not in connections:
                    connections[node] = set()
                if conn not in connections:
                    connections[conn] = set()
                connections[node].add(conn)
                connections[conn].add(node)

    corners = []
    edges = []
    middle = []

    for k, v in connections.items():
        if len(v) == 2:
            corners.append(k)
        elif len(v) == 3:
            edges.append(k)
        elif len(v) == 4:
            middle.append(k)

    n = len(edges) // 4 + 2
    grid = [[None] * n for _ in range(n)]
    grid[0][0] = corners[0]
    placed = set()

    prev = grid[0][0]
    placed.add(prev)
    for i in range(1, n - 1):
        for e in connections[prev]:
            if e in edges and e not in placed:
                grid[0][i] = e
                placed.add(e)
                prev = e
                break
    for c in connections[grid[0][n-2]]:
        if c in corners and c not in placed:
            grid[0][n-1] = c
            placed.add(c)
            break

    for i in range(1, n):
        for idx, node in enumerate(grid[i - 1]):
            (b,) = connections[node] - placed
            grid[i][idx] = b
            placed.add(b)

    actual = {
        '1': [47,30],
        '2': [29,59],
        '3': [56,35]
    }
    def check(g):
        diffs = set()
        cX = 0
        cY = 0
        for y in range(0, n):
            for x in range(0, n):
                if g[y][x] in actual:
                    # print(f'{g[y][x]} at {x}, {y}')
                    diffx = actual[g[y][x]][0] - x
                    diffy = actual[g[y][x]][1] - y
                    diffs.add((diffx,diffy))
                if g[y][x] == '2026':
                    cX = x
                    cY = y
        if len(diffs) == 1:
            for x, y in diffs:
                print(f'{cX + x},{cY + y}')
                
    g = grid
    for _ in range(4):
        check(g)
        check(g[::-1])
        g = [list(r) for r in zip(*g[::-1])]

    print(grid[n // 2][n // 2])


obscured_airfield('day06input-long.txt')