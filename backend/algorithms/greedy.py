import networkx as nx

def greedy_route(graph, stops):
    if len(stops) <= 1:
        return stops[:]
    remaining = stops[1:]
    route = [stops[0]]
    while remaining:
        current = route[-1]
        distances = []
        for stop in remaining:
            try:
                distances.append((nx.shortest_path_length(graph, current, stop, weight="length"), stop))
            except nx.NetworkXNoPath:
                continue
        if not distances:
            raise ValueError("No road connection found between the selected locations")
        next_stop = min(distances)[1]
        route.append(next_stop)
        remaining.remove(next_stop)
    return expand_route(graph, route)

def expand_route(graph, stops):
    full = []
    for a, b in zip(stops, stops[1:]):
        segment = nx.shortest_path(graph, a, b, weight="length")
        full.extend(segment[:-1])
    full.append(stops[-1])
    return full
