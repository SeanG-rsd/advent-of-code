import heapq
import math

def dusty_shed(input_path):
    id_counts = {}

    with open(input_path, "r") as file:
        for l in file:
            line = l.strip()
            id_counts[line] = id_counts.get(line, 0) + 1

    h = []
    for k, v in id_counts.items():
        heapq.heappush(h, (v, k))

    most_common = heapq.nlargest(3, h)
    most_ids = [int(k) for _, k in most_common]

    least_common = heapq.nsmallest(3, h)
    least_ids = [int(k) for _, k in least_common]

    print(math.prod(most_ids))
    print(math.prod(least_ids))

dusty_shed("day1input-long.txt")