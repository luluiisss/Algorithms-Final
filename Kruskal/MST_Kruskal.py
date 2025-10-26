# Minimum Spanning Tree (Kruskal)
# Complexity: O(E log E)

class UnionFind:
    # Disjoint Set Union-Find structure
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            if self.rank[rootX] < self.rank[rootY]:
                self.parent[rootX] = rootY
            elif self.rank[rootX] > self.rank[rootY]:
                self.parent[rootY] = rootX
            else:
                self.parent[rootY] = rootX
                self.rank[rootX] += 1


def kruskal_mst(graph):
    n = len(graph)
    edges = []

    # Build edge list
    for i in range(n):
        for j in range(i + 1, n):
            if graph[i][j] != 0:
                edges.append((graph[i][j], i, j))

    edges.sort()
    uf = UnionFind(n)
    mst = []
    total_cost = 0

    for weight, u, v in edges:
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst.append((u, v, weight))
            total_cost += weight

    print("Forma óptima de cableado (MST):")
    for u, v, w in mst:
        a, b = chr(65 + u), chr(65 + v)
        print(f"  ({a} - {b})  Distancia: {w}")
    print(f"Costo total mínimo: {total_cost} km\n")

    return mst, total_cost


def read_matrix_from_file(filename):
    """Reads a square adjacency matrix from a text file"""
    with open(filename, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]
    n = int(lines[0])
    matrix = [list(map(int, line.split())) for line in lines[1:]]
    return matrix


if __name__ == "__main__":
    for i in range(1, 5):
        filename = f"Kruskal/mst_input{i}.txt"
        print(f"=== Test case {i} ({filename}) ===")
        graph = read_matrix_from_file(filename)
        kruskal_mst(graph)
