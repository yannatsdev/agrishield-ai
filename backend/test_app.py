"""Smoke tests for the AgriShield AI backend skeleton.

Run: python test_app.py   (from the backend/ directory, venv active)
Uses Flask's test client and a temporary SQLite file. No pytest needed.
"""

import os
import tempfile

os.environ["AGRISHIELD_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")

import app as backend  # noqa: E402

client = backend.app.test_client()

# 1. Health check
resp = client.get("/health")
assert resp.status_code == 200, resp.status_code
assert resp.get_json()["status"] == "ok"

# 2. A valid reading is stored (201) and echoed back
resp = client.post(
    "/api/v1/readings",
    json={"device_id": "field-01", "temperature_c": 31.5,
          "humidity_pct": 62, "soil_moisture_pct": 41},
)
assert resp.status_code == 201, resp.get_json()
reading = resp.get_json()
assert reading["id"] == 1
assert reading["device_id"] == "field-01"
assert reading["temperature_c"] == 31.5

# 3. Latest reading for the device
resp = client.get("/api/v1/readings/latest?device_id=field-01")
assert resp.status_code == 200, resp.get_json()
assert resp.get_json()["soil_moisture_pct"] == 41

# 4. Unknown device -> 404 on latest
resp = client.get("/api/v1/readings/latest?device_id=nope")
assert resp.status_code == 404

# 5. Missing device_id -> 400
resp = client.post("/api/v1/readings", json={"temperature_c": 25})
assert resp.status_code == 400

# 6. No sensor value at all -> 400
resp = client.post("/api/v1/readings", json={"device_id": "field-01"})
assert resp.status_code == 400

# 7. Out-of-range value -> 400
resp = client.post(
    "/api/v1/readings",
    json={"device_id": "field-01", "humidity_pct": 150},
)
assert resp.status_code == 400

# 8. Listing, newest first, filtered by device
client.post("/api/v1/readings",
            json={"device_id": "field-02", "temperature_c": 28})
resp = client.get("/api/v1/readings?device_id=field-01")
assert resp.status_code == 200
rows = resp.get_json()
assert len(rows) == 1 and rows[0]["device_id"] == "field-01"

print("All 8 backend smoke tests passed.")
