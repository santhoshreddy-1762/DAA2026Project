import networkx as nx
from algorithms.greedy import expand_route

def dynamic_programming_route(graph, stops):
    n = len(stops)
    if n <= 2:
        return expand_route(graph, stops)
    if n > 12:
        raise ValueError("Dynamic programming supports up to 12 locations; choose Greedy for larger routes")
    distances = {}
    for i in range(n):
        for j in range(n):
            if i != j:
                try:
                    distances[i, j] = nx.shortest_path_length(graph, stops[i], stops[j], weight="length")
                except nx.NetworkXNoPath:
                    distances[i, j] = float("inf")
    dp = {(1, 0): (0, [0])}
    for mask in range(1 << n):
        for last in range(n):
            state = dp.get((mask, last))
            if state is None:
                continue
            cost, path = state
            for nxt in range(1, n):
                if mask & (1 << nxt):
                    continue
                new_mask = mask | (1 << nxt)
                new_cost = cost + distances.get((last, nxt), float("inf"))
                key = (new_mask, nxt)
                if new_cost < dp.get(key, (float("inf"), []))[0]:
                    dp[key] = (new_cost, path + [nxt])
    full_mask = (1 << n) - 1
    choices = [dp[(full_mask, last)] for last in range(n) if (full_mask, last) in dp]
    if not choices:
        raise ValueError("No valid route connects all locations")
    _, order = min(choices, key=lambda item: item[0])
    return expand_route(graph, [stops[i] for i in order])
