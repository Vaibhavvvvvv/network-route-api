import heapq


def shortest_path(edges, start, end):
    graph = {}

    for edge in edges:
        graph.setdefault(edge.source, []).append((edge.destination, edge.latency))

    queue = [(0, start, [])]
    visited = set()

    while queue:
        latency, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        path = path + [node]

        if node == end:
            return latency, path

        for neighbor, weight in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(queue, (latency + weight, neighbor, path))

    return None, None