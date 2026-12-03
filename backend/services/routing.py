
import osmnx as ox
import networkx as nx


def build_road_graph(points):
    latitudes = [float(p["latitude"]) for p in points]
    longitudes = [float(p["longitude"]) for p in points]

    north = max(latitudes) + 0.002
    south = min(latitudes) - 0.002
    east = max(longitudes) + 0.002
    west = min(longitudes) - 0.002

    # Correct OSMnx 2.x bounding box order
    bbox = (west, south, east, north)

    print("Downloading Chennai road network...")
    print("Bounding box:", bbox)

    graph = ox.graph_from_bbox(
        bbox=bbox,
        network_type="drive",
        simplify=True
    )

    if graph.number_of_nodes() == 0:
        raise ValueError("No road network found in this area.")

    print("Road network downloaded successfully!")

    return graph


def route_coordinates(graph, nodes):
    coordinates = []

    for node in nodes:
        data = graph.nodes[node]

        coordinates.append([
            data["y"],
            data["x"]
        ])

    return coordinates


def route_distance_km(graph, nodes):
    total_distance = 0

    for first, second in zip(nodes, nodes[1:]):
        edge_data = graph.get_edge_data(first, second)

        if not edge_data:
            raise ValueError("Route contains a missing road connection.")

        shortest_edge = min(
            item["length"]
            for item in edge_data.values()
        )

        total_distance += shortest_edge

    return total_distance / 1000
