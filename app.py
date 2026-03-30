from flask import Flask, jsonify, send_from_directory, render_template
from flask_cors import CORS
import requests
import datetime
from twilio.rest import Client
import os
app = Flask(__name__)
CORS(app)

FIREBASE_URL = os.getenv('FIREBASE_URL')

# Twilio setup
TWILIO_SID = os.getenv('TWILIO_SID')  
TWILIO_TOKEN = os.getenv('TWILIO_TOKEN')
FROM_WHATSAPP = os.getenv('FROM_WHATSAPP')
TO_WHATSAPP =  os.getenv('TO_WHATSAPP')  
client = Client(TWILIO_SID, TWILIO_TOKEN)

def send_sms(message):
    try:
        client.messages.create(
            body=message,
            from_=FROM_WHATSAPP,
            to=TO_WHATSAPP
        )
        print("WhatsApp message sent!")
    except Exception as e:
        print("Failed to send WhatsApp message:", e)

@app.route('/')
def index():
    try:
        res = requests.get(FIREBASE_URL)
        raw_data = res.json()
        data_list = list(raw_data.values())[-20:] if raw_data else []

        for entry in data_list:
            timestamp = entry.get("timestamp", 0)
            entry["timestamp"] = datetime.datetime.fromtimestamp(timestamp).strftime('%H:%M:%S')

        # Check latest values and send SMS if necessary
        if data_list:
            latest = data_list[-1]
            pH = latest.get("pH", 0)
            tds = latest.get("tds", 0)
            turbidity = latest.get("turbidity", 0)

            if pH < 6.5 or pH > 8.5:
                send_sms(f"[ALERT] Abnormal pH level: {pH},water might be acididc or alkaline")
            if tds > 500:
                send_sms(f"[ALERT] High TDS level: {tds} ppm, water might be hard")
            if turbidity > 30:
                send_sms(f"[ALERT] High Turbidity: {turbidity}% ,water might be unclean")

        return render_template("index.html", entries=data_list)
    except Exception as e:
        return render_template("index.html", entries=[], error=str(e))

@app.route('/get-data')
def get_data():
    try:
        res = requests.get(FIREBASE_URL)
        raw_data = res.json()
        data = []

        if raw_data:
            last_entries = list(raw_data.values())[-20:]
            for entry in last_entries:
                ts = datetime.datetime.fromtimestamp(entry.get("timestamp", 0)).strftime('%H:%M:%S')
                data.append({
                    "pH": entry.get("pH"),
                    "tds": entry.get("tds"),
                    "turbidity": entry.get("turbidity"),
                    "timestamp": ts
                })

        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)
