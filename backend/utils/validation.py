def validate_location(value):
    return isinstance(value, str) and bool(value.strip())

def validate_coordinates(latitude, longitude):
    try:
        lat, lon = float(latitude), float(longitude)
        return -90 <= lat <= 90 and -180 <= lon <= 180
    except (TypeError, ValueError):
        return False

def validate_distance(value):
    try:
        return float(value) > 0
    except (TypeError, ValueError):
        return False

def validate_route_request(data):
    if not isinstance(data, dict):
        return "Request body must be a JSON object"
    points = data.get("points")
    if not isinstance(points, list) or len(points) < 2:
        return "Provide at least a start and destination location"
    if len(points) > 15:
        return "A maximum of 15 locations is supported"
    for index, point in enumerate(points):
        if not isinstance(point, dict):
            return f"Location {index + 1} must be an object"
        if not validate_coordinates(point.get("latitude"), point.get("longitude")):
            return f"Location {index + 1} has invalid latitude or longitude"
    return None
