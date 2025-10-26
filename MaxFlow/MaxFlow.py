from collections import deque

# Maximum Flow (Edmonds–Karp)
# Complexity: O(V * E^2)

def bfs(residual_graph, source, sink, parent):
    """Breadth-First Search to find an augmenting path in the residual graph"""
    visited = [False] * len(residual_graph)
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()
        for v, capacity in enumerate(residual_graph[u]):
            if not visited[v] and capacity > 0:
                queue.append(v)
                visited[v] = True
                parent[v] = u
                if v == sink:
                    return True
    return False


def edmonds_karp(capacity_matrix, source, sink):
    """Computes the maximum flow between source and sink using Edmonds-Karp"""
    n = len(capacity_matrix)
    residual = [row[:] for row in capacity_matrix]
    parent = [-1] * n
    max_flow = 0

    while bfs(residual, source, sink, parent):
        path_flow = float('inf')
        s = sink
        while s != source:
            path_flow = min(path_flow, residual[parent[s]][s])
            s = parent[s]
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = parent[v]
        max_flow += path_flow

    print(f"Maximum possible information flow from node {chr(65+source)} to {chr(65+sink)}: {max_flow} Mbps\n")
    return max_flow


def read_matrix_from_file(filename):
    """Reads a square capacity matrix from a text file"""
    with open(filename, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]
    n = int(lines[0])
    matrix = [list(map(int, line.split())) for line in lines[1:]]
    return matrix


if __name__ == "__main__":
    for i in range(1, 5):
        filename = f"MaxFlow/flow_input{i}.txt"
        print(f"=== Test case {i} ({filename}) ===")
        capacity = read_matrix_from_file(filename)
        edmonds_karp(capacity, 0, len(capacity)-1)
