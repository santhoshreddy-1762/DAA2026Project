import networkx as nx
from algorithms.greedy import expand_route

def backtracking_route(graph, stops):
    if len(stops) <= 2:
        return expand_route(graph, stops)
    if len(stops) > 10:
        raise ValueError("Backtracking supports up to 10 locations; choose Greedy for larger routes")
    best_order, best_cost = None, float("inf")
    def search(current, remaining, order, cost):
        nonlocal best_order, best_cost
        if not remaining:
            if cost < best_cost:
                best_cost, best_order = cost, order[:]
            return
        if cost >= best_cost:
            return
        for nxt in remaining:
            try:
                leg = nx.shortest_path_length(graph, current, nxt, weight="length")
            except nx.NetworkXNoPath:
                continue
            search(nxt, [x for x in remaining if x != nxt], order + [nxt], cost + leg)
    search(stops[0], stops[1:], [stops[0]], 0)
    if best_order is None:
        raise ValueError("No valid route connects all locations")
    return expand_route(graph, best_order)
