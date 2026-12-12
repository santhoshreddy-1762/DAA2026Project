# Ambulance Route Optimizer.
-------------------------------------------------------------------------------------------------------------------------------------
A student project demonstrating ambulance route planning with Python, Flask, OpenStreetMap road data, NetworkX, and a Leaflet map.

## Project structure

```text
Ambulance-Route-Optimizer/
├── backend/
│   ├── algorithms/
│   │   ├── backtracking.py
│   │   ├── brute_force.py
│   │   ├── dynamic_programming.py
│   │   └── greedy.py
│   ├── services/
│   │   └── routing.py
│   ├── utils/
│   │   └── validation.py
│   └── app.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
└── requirements.txt
```

## Requirements

- Python 3.10 or newer (Python 3.13 is supported)
- Internet connection (OSMnx downloads road-network data from OpenStreetMap)
- VS Code or another editor

## Run on Windows / VS Code

1. Extract the ZIP file.
2. Open the `Ambulance-Route-Optimizer` folder in VS Code.
3. Open a terminal in the project folder.
4. Create a virtual environment:

   ```powershell
   py -3.13 -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `.\.venv\Scripts\python.exe` directly in the commands below.

6. Install packages:

   ```powershell
   py -3.13 -m pip install -r requirements.txt
   ```

7. Start the backend:

   ```powershell
   cd backend
   py -3.13 app.py
   ```

8. Open `frontend/index.html` in a browser. If your browser blocks local file requests, use the VS Code Live Server extension and choose **Open with Live Server**.

9. Confirm the backend is running at `http://127.0.0.1:5000/api/health`.

## Using the application

- Enter the start latitude and longitude.
- Enter the destination latitude and longitude.
- Select an algorithm.
- Click **Optimize ambulance route**.
- The route is drawn on the map and its road distance is displayed.

For a quick Chennai test, try start `13.0827, 80.2707` and destination `13.0674, 80.2376`.

## API

`GET /api/health` checks the backend.

`POST /api/optimize` accepts:

```json
{
  "points": [
    {"latitude": 13.0827, "longitude": 80.2707},
    {"latitude": 13.0674, "longitude": 80.2376}
  ],
  "algorithm": "greedy"
}
```

Supported algorithms: `greedy`, `dynamic_programming`, `brute_force`, `backtracking`.

## Notes

- This is an academic demonstration, not a certified emergency dispatch system.
- The prototype uses road distance, not live traffic, road closures, ambulance restrictions, or emergency-service dispatch data.
- Brute force and backtracking are intended for small sets of locations. Greedy is faster for larger sets.
- OpenStreetMap data and internet access are required for route calculation.
