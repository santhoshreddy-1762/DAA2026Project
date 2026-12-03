
from flask import Flask, request, jsonify
from flask_cors import CORS
import traceback
import osmnx as ox

from algorithms.greedy import greedy_route
from algorithms.brute_force import brute_force_route
from algorithms.dynamic_programming import dynamic_programming_route
from algorithms.backtracking import backtracking_route

from utils.validation import validate_route_request
from services.routing import (
    build_road_graph,
    route_coordinates,
    route_distance_km
)

app = Flask(__name__)

CORS(app, resources={r"/api/*": {"origins": "*"}})

ALGORITHMS = {
    "greedy": greedy_route,
    "brute_force": brute_force_route,
    "dynamic_programming": dynamic_programming_route,
    "backtracking": backtracking_route
}


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "message": "Ambulance Route Optimizer backend is running"
    })


@app.route("/api/optimize", methods=["POST", "OPTIONS"])
def optimize():

    if request.method == "OPTIONS":
        return "", 200

    try:
        payload = request.get_json(silent=True) or {}

        print("Received optimization request:", payload)

        error = validate_route_request(payload)

        if error:
            return jsonify({"error": error}), 400

        points = payload["points"]

        algorithm_name = payload.get("algorithm", "greedy")

        if algorithm_name not in ALGORITHMS:
            return jsonify({"error": "Unknown algorithm"}), 400

        print("Downloading road network...")

        graph = build_road_graph(points)

        print("Road network downloaded successfully.")

        node_ids = []

        for point in points:
            node = ox.distance.nearest_nodes(
                graph,
                X=float(point["longitude"]),
                Y=float(point["latitude"])
            )

            node_ids.append(node)

        print("Calculating optimized route...")

        algorithm = ALGORITHMS[algorithm_name]

        ordered_nodes = algorithm(graph, node_ids)

        coordinates = route_coordinates(graph, ordered_nodes)

        distance = route_distance_km(graph, ordered_nodes)

        print("Route calculated successfully.")

        return jsonify({
            "status": "success",
            "algorithm": algorithm_name,
            "distance_km": round(distance, 3),
            "coordinates": coordinates,
            "message": "Route optimized successfully"
        }), 200

    except Exception as exc:

        print("ROUTE CALCULATION ERROR:")
        traceback.print_exc()

        return jsonify({
            "status": "error",
            "error": str(exc),
            "hint": "Check road network download, algorithm implementation and coordinates."
        }), 500


if __name__ == "__main__":
    print("Starting Ambulance Route Optimizer...")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
