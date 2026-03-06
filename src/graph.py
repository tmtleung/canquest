class Graph:
    def __init__(self):
        self.vertices = {}

    def add_vertex(self, vertex):
        self.vertices[vertex.value] = vertex

    def add_edge(self, value1, value2, weight=1.0):
        if value1 in self.vertices and value2 in self.vertices:
            v1 = self.vertices[value1]
            v2 = self.vertices[value2]

            # undirected graph
            v1.add_edge(v2, weight)
            v2.add_edge(v1, weight)
