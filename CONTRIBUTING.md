# Contributing to AgriShield AI

Thank you for helping farmers get better crop protection. Every contribution counts — code, translations, field notes, documentation, and testing.

## How to contribute

1. Check the open issues, or open a new one describing what you want to do.
2. Fork the repository and create a branch from `main`:
   `git checkout -b your-branch-name`
3. Make your change in small, focused commits.
4. Test what you changed (see below).
5. Open a pull request and describe what you changed and why.

## What we need most

- Flutter app: offline sync, local-language voice flows, dashboard.
- Backend: Flask API, disease-detection logic, tests.
- Arduino: sensor wiring, MQTT, battery life.
- Translations into local languages.
- Field testing notes: what worked, what did not, on which phone / sensor.

## Testing

- Flutter: `flutter test` in `app/` (once the app code lands).
- Backend: `pytest` in `backend/` (once the backend code lands).
- Arduino: compile the sketch in the Arduino IDE before opening a pull request.

If you cannot run a test, say so in your pull request — do not claim a test passed.

## Code style

- Follow the existing style in the file you touch.
- Keep functions small and name things in plain English.
- Add a short comment only where the reason is not obvious from the code.

## Code of conduct

By participating, you agree to follow our [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Be respectful, especially with first-time contributors and with farmers testing in the field.
