import collections
import sympy as sp

def lava_flows(input_path):
    known = {}
    unknown = {}
    later = {}

    with open(input_path, 'r') as file:
        for line in file:
            vals = line.strip().split(' ')
            name = vals[0]
            if 'is at' in line:
                coords = vals[-1].split(',')
                known[name] = (int(coords[0]), int(coords[1]))
            elif 'from' in line:
                dist = vals[-3].strip().split(',')
                unknown.setdefault(name, []).append({'type': 'from', 'dist': (int(dist[0]), int(dist[1])), 'related': [vals[-1]]})
                later.setdefault(vals[-1], []).append({'type': 'from', 'dist': (-int(dist[0]), -int(dist[1])), 'related': [name]})
            elif 'between' in line:
                unknown.setdefault(name, []).append({'type': 'between', 'dist': (0,0), 'related': [vals[-1], vals[-3]]})
                later.setdefault(vals[-1], []).append({'type': 'val', 'dist': (0,0), 'related': [name, vals[-3]]})
                later.setdefault(vals[-3], []).append({'type': 'val', 'dist': (0,0), 'related': [name, vals[-1]]})

    visited = set()
    def dfs(key):
        if key in known:
            return known[key]
        if key not in unknown:
            return None
        if key in visited:
            return None

        visited.add(key)

        # print(key)
        while True:
            if len(unknown[key]) == 0:
                visited.remove(key)
                return None
            v = unknown[key].pop()
            # print(v)
            t = v['type']
            dist = v['dist']

            if t == 'from':
                fro = dfs(v['related'][0])
                if fro is None:
                    continue
                pos = (dist[0] + fro[0], dist[1] + fro[1])
                break
            elif t == 'between':
                left = dfs(v['related'][0])
                right = dfs(v['related'][1])
                if left is None or right is None:
                    continue
                pos = ((left[0] + right[0]) // 2, (left[1] + right[1]) // 2)
                break
            elif t == 'val':
                big = dfs(v['related'][0])
                other = dfs(v['related'][1])
                print(key)
                if big is None or other is None:
                    continue
                pos = (big[0] * 2 - other[0], big[1] * 2 - other[1])
                break
        

        # print(f'{key}: {pos}')
        known[key] = pos
        return pos


    dfs('SHOVEL')
    print(known['SHOVEL'])
    print('next')
    for k, v in later.items():
        if k in known:
            continue
        unknown.setdefault(k, [])
        unknown[k] += v

    visited = set()
    dfs('X')
    print('X' in known)

def lava_flows_part2(input_path):
    symbols = {}

    def pos(name):
        if name not in symbols:
            symbols[name] = sp.symbols(f'{name}_x {name}_y')
        return symbols[name]

    eqs = []

    with open(input_path, 'r') as file:
            for line in file:
                vals = line.strip().split(' ')
                name = vals[0]
                if 'is at' in line:
                    coords = vals[-1].split(',')
                    ax, ay = pos(name)
                    eqs.append(ax - int(coords[0]))
                    eqs.append(ay - int(coords[1]))
                elif 'from' in line:
                    dist = vals[-3].strip().split(',')
                    ax, ay = pos(name)
                    bx, by = pos(vals[-1])
                    eqs.append(ax - bx - int(dist[0]))
                    eqs.append(ay - by - int(dist[1]))
                elif 'between' in line:
                    ax, ay = pos(name)
                    bx, by = pos(vals[-3])
                    cx, cy = pos(vals[-1])
                    eqs.append(2 * ax - bx - cx)
                    eqs.append(2 * ay - by - cy)

    all_symbols = [s for pair in symbols.values() for s in pair]
    (sol,) = sp.linsolve(eqs, all_symbols)
    values = dict(zip(all_symbols, sol))
    print(values[pos('X')[0]], values[pos('X')[1]])

lava_flows_part2('day07input-long.txt')