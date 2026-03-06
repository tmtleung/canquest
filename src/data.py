from graph import Graph
import graph
from vertex import Vertex


def build_graph():
    graph = Graph()

    # Create hub locations
    mission = Vertex("Mission", "hub")
    valencia = Vertex("Valencia St", "hub")
    dolores = Vertex("Dolores Park", "hub")
    wharf = Vertex("Fisherman's Wharf", "hub")
    embarcadero = Vertex("Embarcadero", "hub")
    chase = Vertex("Chase Center", "hub")

    # Create opportunity nodes
    valencia_bins = Vertex("Valencia Coffee Corridor Bins", "opportunity")
    dolores_bins = Vertex("Dolores Picnic Area Bins", "opportunity")
    mission_bins = Vertex("Mission Street Food Truck Bins", "opportunity")
    pier39_bins = Vertex("Pier 39 Tourist Bins", "opportunity")
    ferry_bins = Vertex("Ferry Building Market Bins", "opportunity")
    chase_bins = Vertex("Chase Center Event Bins", "opportunity")

    # Add vertices to graph
    vertices = [
        mission,
        valencia,
        dolores,
        wharf,
        embarcadero,
        chase,
        valencia_bins,
        dolores_bins,
        mission_bins,
        pier39_bins,
        ferry_bins,
        chase_bins,
    ]

    for v in vertices:
        graph.add_vertex(v)

    # Connect hub locations
    graph.add_edge("Mission", "Valencia St", 0.3)
    graph.add_edge("Mission", "Dolores Park", 0.4)
    graph.add_edge("Valencia St", "Dolores Park", 0.2)

    graph.add_edge("Embarcadero", "Fisherman's Wharf", 1.1)
    graph.add_edge("Embarcadero", "Chase Center", 1.3)

    # Connect opportunity nodes
    graph.add_edge("Valencia St", "Valencia Coffee Corridor Bins", 0.05)
    graph.add_edge("Valencia St", "Mission Street Food Truck Bins", 0.07)
    graph.add_edge("Dolores Park", "Dolores Picnic Area Bins", 0.05)
    graph.add_edge("Fisherman's Wharf", "Pier 39 Tourist Bins", 0.03)
    graph.add_edge("Embarcadero", "Ferry Building Market Bins", 0.04)
    graph.add_edge("Chase Center", "Chase Center Event Bins", 0.02)

    return graph
