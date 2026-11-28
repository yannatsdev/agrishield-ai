# Backend — AgriShield AI

Minimal Flask API (clean-room rebuild): it receives environmental readings
from the field device, stores them in SQLite, and serves them to the app.
No disease detection yet — see `docs/ROADMAP.md`.

## Run it

```bash
cd backend
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
# listening on http://127.0.0.1:5000
```

Use another database file with `AGRISHIELD_DB=/path/to/file.db`.

## Try it

```bash
curl http://127.0.0.1:5000/health

curl -X POST http://127.0.0.1:5000/api/v1/readings \
  -H 'Content-Type: application/json' \
  -d '{"device_id": "field-01", "temperature_c": 31.5,
       "humidity_pct": 62, "soil_moisture_pct": 41}'

curl 'http://127.0.0.1:5000/api/v1/readings?device_id=field-01'
curl 'http://127.0.0.1:5000/api/v1/readings/latest?device_id=field-01'
```

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | `/health` | Liveness check, `{"status": "ok", ...}` |
| POST | `/api/v1/readings` | Store one reading (201, or 400 with an error) |
| GET | `/api/v1/readings` | List readings, newest first (`?device_id=`, `?limit=`, max 100) |
| GET | `/api/v1/readings/latest` | Newest reading for one device (`?device_id=` required, 404 if none) |

Reading fields: `device_id` (required string), `recorded_at` (optional
ISO-8601 string, server time if omitted), and any of `temperature_c`,
`humidity_pct`, `soil_moisture_pct`, `light_lux`, `wind_speed_ms`.
Values outside plausible physical ranges are rejected with a 400.

## Tests

```bash
.venv/bin/python test_app.py
```

No test framework needed — plain asserts against Flask's test client,
using a temporary database file.

## Security note

This skeleton has no authentication and binds to localhost only.
Do not expose it publicly as-is.
