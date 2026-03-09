# CanQuest
**Urban Aluminum Opportunity Explorer**

## Overview

CanQuest is a small graph-based recommendation program that helps identify nearby recycling opportunities and the shortest routes to reach them.

The program models parts of San Francisco as a graph of locations (vertices) connected by walkable paths (edges). When a user selects a starting location, the system searches the graph for nearby recycling opportunities and calculates the shortest routes to reach them.

This project demonstrates how classical graph algorithms can be used to solve real-world navigation and discovery problems.

## Inspiration

The idea for CanQuest came from a moment while walking through San Francisco. I noticed a recently laid off young man collecting aluminum cans around the city to help bridge a financial gap. From a distance, it was clear he was moving thoughtfully between places where recyclables were likely to be found.

It struck me as a reminder that people often find creative and resourceful ways to get through difficult seasons. That observation inspired the idea behind this project: modeling the city as a network of locations where small opportunities might exist, and using algorithms to help navigate them efficiently.

CanQuest is both a technical exercise in graph algorithms and a reflection on resilience and resourcefulness in everyday life.

## How It Works

The city is represented as a **graph**:

- **Vertices (nodes)** represent locations in the city  
- **Edges** represent walking paths between locations  
- **Edge weights** represent approximate distances between locations

There are two types of nodes in the graph:

| Node Type | Description |
|-----------|-------------|
| Hub | Major city locations (Mission, Valencia St, Dolores Park, etc.) |
| Opportunity | Places where recyclable aluminum cans may be found |

When a starting location is selected, the program searches the graph to find nearby opportunities and determines the most efficient routes to reach them.

## Algorithms Used

### Breadth-First Search (BFS)

BFS is used to discover opportunity nodes that are reachable from the selected starting location.

This ensures the program first identifies **all possible recycling opportunities** within the connected portion of the graph.

### Dijkstra’s Algorithm

Once opportunities are discovered, **Dijkstra’s algorithm** calculates the **shortest path** from the starting location to each opportunity node.

This allows the program to recommend the most efficient routes.

### A* Search (Extension)

An A* search implementation was also developed using Euclidean distance heuristics. While not required for the core workflow, it demonstrates how heuristic search can optimize pathfinding in larger graphs.

## Example Run

```
Welcome to CanQuest!
Urban aluminum opportunity explorer

Available starting locations:

1. Mission
2. Valencia St
3. Dolores Park
4. Fisherman's Wharf
5. Embarcadero
6. Chase Center
0. Exit

Choose a starting location (number): 1

Scanning from Mission...

Nearby recycling bins:

• Valencia Coffee Corridor Bins — 0.35 miles away
  Route: Mission → Valencia St → Valencia Coffee Corridor Bins

• Mission Street Food Truck Bins — 0.37 miles away
  Route: Mission → Valencia St → Mission Street Food Truck Bins

• Dolores Picnic Area Bins — 0.45 miles away
  Route: Mission → Dolores Park → Dolores Picnic Area Bins
```
## Project Structure

```text
canquest
│
├── src
│   ├── algorithms.py
│   ├── data.py
│   ├── graph.py
│   ├── main.py
│   └── vertex.py
│
├── README.md
└── .gitignore
```

## How to Run

Clone the repository and run the program from the project root:
```text
python3 src/main.py
Follow the prompt to select a starting location.
```

## Future Improvements

Possible extensions for this project include:

- Visualizing the graph on a map
- Expanding the dataset to include more city locations
- Integrating real map distance data
- Adding a recommendation score based on probability of finding recyclables
- Comparing performance of Dijkstra vs A* on larger graphs

## License

This project is licensed under the MIT License.