import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from algorithms.greedy import greedy_route
from algorithms.brute_force import brute_force_route
from algorithms.dynamic_programming import dynamic_programming_route
from algorithms.backtracking import backtracking_route
from utils.validation import validate_route_request
from services.routing import build_road_graph, route_coordinates, route_distance_km

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)

@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

ALGORITHMS = {
    "greedy": greedy_route,
    "brute_force": brute_force_route,
    "dynamic_programming": dynamic_programming_route,
    "backtracking": backtracking_route,
}

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "message": "Ambulance Route Optimizer backend is running"})

@app.post("/api/optimize")
def optimize():
    payload = request.get_json(silent=True) or {}
    error = validate_route_request(payload)
    if error:
        return jsonify({"error": error}), 400

    points = payload["points"]
    algorithm_name = payload.get("algorithm", "greedy")
    if algorithm_name not in ALGORITHMS:
        return jsonify({"error": "Unknown algorithm"}), 400

    try:
        graph = build_road_graph(points)
        node_ids = []
        import osmnx as ox
        for point in points:
            node_ids.append(ox.distance.nearest_nodes(graph, point["longitude"], point["latitude"]))

        algorithm = ALGORITHMS[algorithm_name]
        ordered_nodes = algorithm(graph, node_ids)
        coordinates = route_coordinates(graph, ordered_nodes)
        distance = route_distance_km(graph, ordered_nodes)

        return jsonify({
            "algorithm": algorithm_name,
            "distance_km": round(distance, 3),
            "coordinates": coordinates,
            "message": "Route optimized successfully"
        })
    except Exception as exc:
        return jsonify({"error": str(exc), "hint": "Check your internet connection and try again. OpenStreetMap road data is downloaded when a route is requested."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
