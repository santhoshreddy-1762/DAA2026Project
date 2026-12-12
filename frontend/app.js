const API_URL = ""; // Use the same host for local and deployed frontend/backend.
const map = L.map("map").setView([13.0827, 80.2707], 12);
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);
let routeLayer = null;
let markers = [];

const $ = id => document.getElementById(id);
function setMessage(message, error = false) {
  $("message").textContent = message;
  $("message").style.color = error ? "#c0392b" : "#6f8189";
}
function clearMap() {
  if (routeLayer) map.removeLayer(routeLayer);
  markers.forEach(marker => map.removeLayer(marker));
  markers = [];
}
$("locateBtn").addEventListener("click", () => {
  if (!navigator.geolocation) return setMessage("Geolocation is not supported by this browser.", true);
  setMessage("Getting your location...");
  navigator.geolocation.getCurrentPosition(position => {
    $("startLat").value = position.coords.latitude.toFixed(6);
    $("startLon").value = position.coords.longitude.toFixed(6);
    setMessage("Current location added as the starting point.");
  }, () => setMessage("Location permission denied. Enter coordinates manually.", true));
});
$("routeBtn").addEventListener("click", async () => {
  const points = [
    {latitude: Number($("startLat").value), longitude: Number($("startLon").value)},
    {latitude: Number($("endLat").value), longitude: Number($("endLon").value)}
  ];
  if (points.some(p => !Number.isFinite(p.latitude) || !Number.isFinite(p.longitude) ||
      Math.abs(p.latitude) > 90 || Math.abs(p.longitude) > 180)) {
    return setMessage("Please enter valid latitude and longitude values.", true);
  }
  $("routeBtn").disabled = true;
  $("routeBtn").textContent = "Calculating route...";
  setMessage("Downloading road network and calculating the route. This may take a moment.");
  $("result").classList.add("hidden");
  try {
    const response = await fetch(`${API_URL}/api/optimize`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({points, algorithm: $("algorithm").value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to calculate route");
    clearMap();
    routeLayer = L.polyline(data.coordinates, {color:"#0aa99b",weight:6,opacity:.9}).addTo(map);
    points.forEach((point, index) => {
      const marker = L.marker([point.latitude, point.longitude]).addTo(map)
        .bindPopup(index === 0 ? "Ambulance starting point" : "Destination");
      markers.push(marker);
    });
    map.fitBounds(routeLayer.getBounds(), {padding:[35,35]});
    $("distance").textContent = `${data.distance_km} km`;
    $("algorithmName").textContent = `Algorithm: ${data.algorithm.replaceAll("_"," ")}`;
    $("result").classList.remove("hidden");
    setMessage(data.message);
  } catch (error) {
    setMessage(error.message, true);
  } finally {
    $("routeBtn").disabled = false;
    $("routeBtn").innerHTML = 'Optimize ambulance route <span>→</span>';
  }
});
fetch(`${API_URL}/api/health`).then(r => r.json()).then(() => setMessage("Backend connected. Enter locations to begin."))
  .catch(() => setMessage("Backend not connected. Start the Flask server first.", true));
