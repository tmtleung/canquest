class Vertex:
    def __init__(self, value, node_type="hub"):
        self.value = value
        self.node_type = node_type
        self.edges = {}

    def add_edge(self, vertex, weight=1.0):
        self.edges[vertex] = weight

    def __str__(self):
        return f"Vertex({self.value}, {self.node_type})"
