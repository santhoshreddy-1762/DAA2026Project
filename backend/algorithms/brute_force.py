from itertools import permutations
import networkx as nx
from algorithms.greedy import expand_route

def brute_force_route(graph, stops):
    if len(stops) <= 2:
        return expand_route(graph, stops)
    start, middle = stops[0], stops[1:]
    best_order, best_cost = None, float("inf")
    for order in permutations(middle):
        candidate = (start,) + order
        cost = 0
        try:
            for a, b in zip(candidate, candidate[1:]):
                cost += nx.shortest_path_length(graph, a, b, weight="length")
        except nx.NetworkXNoPath:
            continue
        if cost < best_cost:
            best_cost, best_order = cost, candidate
    if best_order is None:
        raise ValueError("No valid route connects all locations")
    return expand_route(graph, list(best_order))
