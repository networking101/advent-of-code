import heapq

with open("input", "r") as fp:
    lines = [line.strip() for line in fp]

# light: neighbors
graph = {}

for line in lines:
    a, b = line.split("-")
    a = int(a)
    b = [int(x) for x in b.split(",")]

    graph[a] = b

# find all neighbors to each light
neighbors_graph = {}
for k, v in graph.items():
    if k not in neighbors_graph:
        neighbors_graph[k] = []
    for neigh in v:
        if neigh not in neighbors_graph:
            neighbors_graph[neigh] = []
        neighbors_graph[k].append(neigh)
        neighbors_graph[neigh].append(k)

# positions will identify the distance from the edge
positions = {}
queue = []

# pull out all corners and edges first
for light, neighbors in neighbors_graph.items():
    if len(neighbors) == 2 or len(neighbors) == 3:
        heapq.heappush(queue, (0, light, ))
        positions[light] = 0

while queue:
    # the last item is the middle, we are done
    if len(queue) == 1:
        break

    distance, light = heapq.heappop(queue)

    neighbors = neighbors_graph[light]

    for neigh in neighbors:
        if neigh not in positions and neigh not in queue:
            positions[neigh] = distance + 1
            heapq.heappush(queue, (distance + 1, neigh))

final = queue.pop(0)
print(final[1])


# gold
# get corners
directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
corners = []
for k, v in neighbors_graph.items():
    if len(v) == 2:
        corners.append(k)

for z in range(4):
    # start with first corner as reference point
    start = corners[z]
    temp_positions = {start: (0, 0)}
    found = []

    # start with giving coords to the edge nodes
    def get_edges(curr, curr_d):
        light, coords = curr
        found.append(light)

        for neigh in neighbors_graph[light]:
            if neigh in corners and neigh not in found:
                y, x = coords
                deltay, deltax = directions[curr_d]
                new_pos = (y + deltay, x + deltax)
                # temp_positions[new_pos] = neigh
                temp_positions[neigh] = new_pos

                get_edges((neigh, new_pos), curr_d + 1)

            if len(neighbors_graph[neigh]) == 3 and neigh not in found:
                y, x = coords
                deltay, deltax = directions[curr_d]
                new_pos = (y + deltay, x + deltax)
                # temp_positions[new_pos] = neigh
                temp_positions[neigh] = new_pos

                get_edges((neigh, new_pos), curr_d)
                break

        return

    get_edges((start, (0, 0)), 0)

    while len(found) < len(neighbors_graph):
        for light, neighbors in neighbors_graph.items():
            if light in found:
                continue

            found_neighbors = []
            for neigh in neighbors:
                if neigh in found:
                    found_neighbors.append(neigh)

            if len(found_neighbors) == 2:
                if temp_positions[found_neighbors[0]][0] == temp_positions[found_neighbors[1]][0] or temp_positions[found_neighbors[0]][1] == temp_positions[found_neighbors[1]][1]:
                    newy = int((temp_positions[found_neighbors[0]][0] + temp_positions[found_neighbors[1]][0]) / 2)
                    newx = int((temp_positions[found_neighbors[0]][1] + temp_positions[found_neighbors[1]][1]) / 2)
                    temp_positions[light] = (newy, newx)

                else:
                    a = temp_positions[found_neighbors[0]][0]
                    b = temp_positions[found_neighbors[1]][1]
                    if (a, b) in temp_positions.values():
                        a = temp_positions[found_neighbors[1]][0]
                        b = temp_positions[found_neighbors[0]][1]
                        assert (a, b) not in temp_positions.values()
                    temp_positions[light] = (a, b)
                
                found.append(light)

            if len(found_neighbors) >= 3:
                a = temp_positions[found_neighbors[0]]
                b = temp_positions[found_neighbors[1]]
                c = temp_positions[found_neighbors[2]]

                newy = sorted([a[0], b[0], c[0]])[1]
                newx = sorted([a[1], b[1], c[1]])[1]

                temp_positions[light] = (newy, newx)
                found.append(light)

    y1, x1 = temp_positions[1]
    y2, x2 = temp_positions[2]
    y3, x3 = temp_positions[3]
    y2026, x2026 = temp_positions[2026]

    if x1 - x2 == 18 and x3 - x2 == 27 and x3 - x1 == 9 and y2 - y1 == 29 and y2 - y3 == 24 and y3 - y1 == 5:
        print(f"{47 - x1 + x2026},{30 - y1 + y2026}")