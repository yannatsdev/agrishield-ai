# 🌱 AgriShield AI

**Open-source crop protection for African smallholder farmers.**

AgriShield AI helps farmers detect crop diseases early, monitor their fields in real time, and get practical advice — including offline, and by voice in local languages.

> Status: clean rebuild, in progress. This repository is being rebuilt from scratch so it is easy to contribute to, review, and reuse. The first working code is the backend skeleton in `backend/` — the Flutter app and the Arduino sketch are next (see `docs/ROADMAP.md`).

## What it is

- **Mobile app (Flutter):** modern interface, offline mode with smart sync, multi-language support, voice notifications.
- **Backend (Python Flask):** REST API, on-device-optimised AI models, SQLite local storage, WebSockets for real-time updates.
- **IoT device (Arduino):** environmental sensors — temperature and humidity (DHT11), soil moisture, light, wind speed — connected over Wi-Fi (ESP8266) via MQTT, powered by a LiPo battery.

## Who it is for

Smallholder farmers in Africa who farm with low connectivity, local languages, and affordable hardware — the users commercial agri-tech tools usually ignore.

## Origin

AgriShield AI was first built as a Hackathon IA 2024 project — see the original repository [`yannatsdev/agrishield`](https://github.com/yannatsdev/agrishield). This repository is a clean rebuild of that concept, with a clear licence, contribution guide, and documentation. No code has been copied here yet; code added here will carry its attribution.

## Quick start

The first working code is here: the backend skeleton in `backend/`
(Flask API, SQLite storage, 8 smoke tests). The Flutter app and the
Arduino sketch are next — see [`docs/ROADMAP.md`](docs/ROADMAP.md).

```bash
cd backend
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
# listening on http://127.0.0.1:5000 — see backend/README.md for curl examples
```

Until the app and device code land, you can help by:

1. Reading [`ARCHITECTURE.md`](ARCHITECTURE.md)
2. Opening an issue for a missing piece (see `.github/ISSUE_TEMPLATE/`)
3. Reading [`CONTRIBUTING.md`](CONTRIBUTING.md) before your first pull request

## Contributing

Contributions are welcome — code, translations into local languages, field testing, documentation, and hardware notes. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and our [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Security

Found a security issue? Do not open a public issue. See [`SECURITY.md`](SECURITY.md).

## Licence

MIT — see [`LICENSE`](LICENSE).
