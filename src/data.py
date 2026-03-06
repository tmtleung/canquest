from graph import Graph
from vertex import Vertex


def build_graph():
    graph = Graph()

    # Hub locations
    mission = Vertex("Mission", "hub", 1, 1)
    valencia = Vertex("Valencia St", "hub", 2, 1)
    dolores = Vertex("Dolores Park", "hub", 2, 2)
    wharf = Vertex("Fisherman's Wharf", "hub", 6, 5)
    embarcadero = Vertex("Embarcadero", "hub", 5, 4)
    chase = Vertex("Chase Center", "hub", 5, 1)

    # Opportunity nodes
    valencia_bins = Vertex("Valencia Coffee Corridor Bins", "opportunity", 2, 1)
    dolores_bins = Vertex("Dolores Picnic Area Bins", "opportunity", 2, 2)
    mission_bins = Vertex("Mission Street Food Truck Bins", "opportunity", 1, 1)
    pier39_bins = Vertex("Pier 39 Tourist Bins", "opportunity", 6, 5)
    ferry_bins = Vertex("Ferry Building Market Bins", "opportunity", 5, 4)
    chase_bins = Vertex("Chase Center Event Bins", "opportunity", 5, 1)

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

    # Hub-to-hub
    graph.add_edge("Mission", "Valencia St", 0.3)
    graph.add_edge("Mission", "Dolores Park", 0.4)
    graph.add_edge("Valencia St", "Dolores Park", 0.2)
    graph.add_edge("Embarcadero", "Fisherman's Wharf", 1.1)
    graph.add_edge("Embarcadero", "Chase Center", 1.3)

    # Hub-to-opportunity
    graph.add_edge("Valencia St", "Valencia Coffee Corridor Bins", 0.05)
    graph.add_edge("Valencia St", "Mission Street Food Truck Bins", 0.07)
    graph.add_edge("Dolores Park", "Dolores Picnic Area Bins", 0.05)
    graph.add_edge("Fisherman's Wharf", "Pier 39 Tourist Bins", 0.03)
    graph.add_edge("Embarcadero", "Ferry Building Market Bins", 0.04)
    graph.add_edge("Chase Center", "Chase Center Event Bins", 0.02)

    return graph
