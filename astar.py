import heapq  # import heap queue for priority queue behavior

graph = {  # adjacency list representing the weighted graph
    "A": [("B", 4), ("C", 2)],
    "B": [("D", 3), ("E", 1)],
    "C": [("F", 5), ("E", 1)],
    "D": [],
    "E": [("G", 2)],
    "F": [("G", 1)],
    "G": []
}

heuristic = {  # heuristic values estimating cost from each node to the goal
    "A": 7,
    "B": 6,
    "C": 2,
    "D": 1,
    "E": 0,
    "F": 1,
    "G": 0
}

start = "A"  # starting node
goal = "E"  # goal node we want to reach

pq = [(heuristic[start], 0, start, [])]  # priority queue storing (f, g, node, path)

while pq:  # continue until there are no nodes to explore
    f, g, node, path = heapq.heappop(pq)  # pop the node with lowest estimated total cost
    if node == goal:  # if we reached the goal node
        print("Path:", " -> ".join(path + [node]))  # print the path taken
        print("Cost:", g)  # print the actual cost to reach the goal
        break  # stop the search
    for neighbor, cost in graph[node]:  # examine each outgoing edge
        new_g = g + cost  # actual cost from start to the neighbor
        new_f = new_g + heuristic[neighbor]  # estimated total cost via neighbor
        heapq.heappush(pq, (new_f, new_g, neighbor, path + [node]))  # add neighbor to the queue
    