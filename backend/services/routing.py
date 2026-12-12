import osmnx as ox
import networkx as nx


def build_road_graph(points):
    latitudes = [p["latitude"] for p in points]
    longitudes = [p["longitude"] for p in points]

    north = max(latitudes) + 0.025
    south = min(latitudes) - 0.025
    east = max(longitudes) + 0.025
    west = min(longitudes) - 0.025

    graph = ox.graph_from_bbox(
        (west, south, east, north),
        network_type="drive",
        simplify=True
    )

    return graph


def route_coordinates(graph, nodes):
    result = []
    for node in nodes:
        data = graph.nodes[node]
        result.append([data["latitude"] if "latitude" in data else data["y"],
                       data["longitude"] if "longitude" in data else data["x"]])
    return result

def route_distance_km(graph, nodes):
    total = 0.0
    for first, second in zip(nodes, nodes[1:]):
        edge_data = graph.get_edge_data(first, second)
        if not edge_data:
            continue
        total += min(item.get("length", 0) for item in edge_data.values())
    return total / 1000
