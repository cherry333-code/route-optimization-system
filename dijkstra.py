import heapq

def dijkstra(graph, start):
    pq = [(0, start, None)]
    dist = {node: float("inf") for node in graph}
    parent = {}

    dist[start] = 0

    while pq:
        cur_dist, node, prev_mode = heapq.heappop(pq)

        if cur_dist > dist[node]:
            continue

        for neighbor, weight, mode in graph[node]:
            transfer_penalty = 5 if prev_mode and prev_mode != mode else 0
            new_dist = cur_dist + weight + transfer_penalty

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = node
                heapq.heappush(pq, (new_dist, neighbor, mode))

    return dist, parent
