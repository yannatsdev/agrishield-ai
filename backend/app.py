"""AgriShield AI — backend skeleton (clean-room rebuild).

Minimal Flask API that receives environmental readings from the field
device, stores them in SQLite, and serves them back to the mobile app.

What this file does NOT do (yet, on purpose):
- no disease detection and no AI model — readings are stored as-is;
- no authentication — do not expose this on the public internet;
- no MQTT broker — the Arduino device posts readings over HTTP for now,
  MQTT is planned in docs/ROADMAP.md.

Written from scratch for the agrishield-ai clean rebuild. No code was
copied from the original Hackathon IA 2024 repository.
"""

import os
import sqlite3
from datetime import datetime, timezone

from flask import Flask, g, jsonify, request

DATABASE = os.environ.get("AGRISHIELD_DB", "agrishield.db")

# Plausible physical ranges, used only to reject obviously bad readings.
RANGES = {
    "temperature_c": (-20.0, 60.0),
    "humidity_pct": (0.0, 100.0),
    "soil_moisture_pct": (0.0, 100.0),
    "light_lux": (0.0, 200_000.0),
    "wind_speed_ms": (0.0, 60.0),
}

SENSOR_FIELDS = tuple(RANGES)

app = Flask(__name__)


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute(
            """CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT NOT NULL,
                recorded_at TEXT NOT NULL,
                temperature_c REAL,
                humidity_pct REAL,
                soil_moisture_pct REAL,
                light_lux REAL,
                wind_speed_ms REAL
            )"""
        )
        g.db.commit()
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def _validate(payload):
    """Return (cleaned_dict, error_message)."""
    if not isinstance(payload, dict):
        return None, "body must be a JSON object"
    device_id = payload.get("device_id")
    if not isinstance(device_id, str) or not device_id.strip():
        return None, "device_id is required (non-empty string)"
    cleaned = {"device_id": device_id.strip()}
    for field in SENSOR_FIELDS:
        value = payload.get(field)
        if value is None:
            cleaned[field] = None
            continue
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return None, f"{field} must be a number"
        low, high = RANGES[field]
        if not low <= float(value) <= high:
            return None, f"{field} must be between {low} and {high}"
        cleaned[field] = float(value)
    if all(cleaned[f] is None for f in SENSOR_FIELDS):
        return None, "at least one sensor value is required"
    recorded_at = payload.get("recorded_at")
    if recorded_at is None:
        cleaned["recorded_at"] = datetime.now(timezone.utc).isoformat()
    elif isinstance(recorded_at, str) and recorded_at.strip():
        cleaned["recorded_at"] = recorded_at.strip()
    else:
        return None, "recorded_at must be an ISO-8601 string"
    return cleaned, None


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "agrishield-ai-backend"})


@app.post("/api/v1/readings")
def create_reading():
    payload, error = _validate(request.get_json(silent=True))
    if error:
        return jsonify({"error": error}), 400
    db = get_db()
    cur = db.execute(
        """INSERT INTO readings
           (device_id, recorded_at, temperature_c, humidity_pct,
            soil_moisture_pct, light_lux, wind_speed_ms)
           VALUES (:device_id, :recorded_at, :temperature_c, :humidity_pct,
                   :soil_moisture_pct, :light_lux, :wind_speed_ms)""",
        payload,
    )
    db.commit()
    return jsonify({"id": cur.lastrowid, **payload}), 201


@app.get("/api/v1/readings")
def list_readings():
    device_id = request.args.get("device_id")
    try:
        limit = int(request.args.get("limit", 50))
    except ValueError:
        return jsonify({"error": "limit must be an integer"}), 400
    limit = max(1, min(limit, 100))
    db = get_db()
    if device_id:
        rows = db.execute(
            "SELECT * FROM readings WHERE device_id = ?"
            " ORDER BY id DESC LIMIT ?",
            (device_id, limit),
        ).fetchall()
    else:
        rows = db.execute(
            "SELECT * FROM readings ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.get("/api/v1/readings/latest")
def latest_reading():
    device_id = request.args.get("device_id")
    if not device_id:
        return jsonify({"error": "device_id query parameter is required"}), 400
    db = get_db()
    row = db.execute(
        "SELECT * FROM readings WHERE device_id = ? ORDER BY id DESC LIMIT 1",
        (device_id,),
    ).fetchone()
    if row is None:
        return jsonify({"error": "no readings for this device yet"}), 404
    return jsonify(dict(row))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
