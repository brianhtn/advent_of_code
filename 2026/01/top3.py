from collections import defaultdict

d = defaultdict(int)

with open('input.txt') as f:
    for l in f:
        d[l.strip()] += 1

import heapq

heap = []

# Do -v for part 1, v for part 2
for k, v in d.items():
    heapq.heappush(heap, (v, k))

tot = 1

x1 = int(heapq.heappop(heap)[1])
x2 = int(heapq.heappop(heap)[1])
x3 = int(heapq.heappop(heap)[1])

print(x1*x2*x3)
