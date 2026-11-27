# Architecture

AgriShield AI has three parts that work together, and each one must work on its own when the network is down.

## 1. Mobile app — `app/` (Flutter)

- Modern Material 3 interface, smooth animations.
- Offline mode: data is stored locally and synced when connectivity returns.
- Multi-language support, including local languages.
- Voice notifications: contextual audio messages for farmers.

## 2. Backend — `backend/` (Python Flask)

- RESTful API, built to scale.
- AI models optimised for mobile / low-resource use.
- SQLite for local storage.
- WebSockets for real-time communication.

## 3. IoT device — `arduino/`

Environmental sensors:

- DHT11 — temperature and humidity
- Soil moisture sensor
- Light sensor
- Anemometer — wind speed

Connectivity and power:

- ESP8266 Wi-Fi module, MQTT communication
- 3.7 V LiPo battery

## Data flow

```
Sensors (Arduino) → MQTT → Backend (Flask) → App (Flutter)
                                          ↘ Voice / local-language advice
```

The app is the farmer's main interface. The backend stores and analyses the data. The Arduino device only collects environmental data — it never makes a farming decision on its own.
