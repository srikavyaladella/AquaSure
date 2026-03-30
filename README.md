# IoT-Based Water Quality Monitoring System

A simple Flask-based water quality dashboard with Firebase data fetch and Twilio WhatsApp alerting.

## Features

- Fetches last 20 entries from Firebase realtime database via `FIREBASE_URL`
- Displays values (pH, TDS, turbidity, timestamp) in web UI
- Sends WhatsApp alerts using Twilio for abnormal water quality thresholds
- API endpoint `/get-data` returns JSON payload for charting
- Use values.py to stimulate IoT device values

## Requirements

- Python 3.9+
- `pip install -r requirements.txt`

## Environment Variables

Set these before running:

- `FIREBASE_URL` (Firebase Realtime DB URL)
- `TWILIO_SID`
- `TWILIO_TOKEN`
- `FROM_WHATSAPP` (e.g. `whatsapp:+14155238886`)
- `TO_WHATSAPP` (target number in whatsapp format)

## Run

1. Install deps:

```bash
pip install -r requirements.txt
```

2. Export env vars (macOS/Linux):

```bash
export FIREBASE_URL="https://<your-firebase>.firebaseio.com/.json"
export TWILIO_SID="your_twilio_sid"
export TWILIO_TOKEN="your_twilio_token"
export FROM_WHATSAPP="whatsapp:+14155238886"
export TO_WHATSAPP="whatsapp:+<your-number>"
```

3. Start server:

```bash
python3 app.py
```

4. Open browser at `http://127.0.0.1:5000/`

## Notes

- `debug=True` is enabled in `app.py`; disable for production.
- The app uses `requests` to read values from Firebase; ensure your DB has read permission.
- Alerts are sent when:
  - pH < 6.5 or > 8.5
  - TDS > 500
  - Turbidity > 30
