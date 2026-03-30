import firebase_admin
from firebase_admin import credentials
from firebase_admin import db
import random
from datetime import datetime

# Initialize Firebase (replace with your credentials path)
cred = credentials.Certificate("path/to/serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://your-project.firebaseio.com'
})

def send_random_values():
    """Send random values to Firebase"""
    ref = db.reference('sensor_data')
    
    data = {
        'temperature': round(random.uniform(20, 30), 2),
        'humidity': random.randint(30, 80),
        'pressure': round(random.uniform(1000, 1020), 2),
        'timestamp': datetime.now().isoformat()
    }
    
    ref.push(data)
    print(f"Sent data: {data}")

if __name__ == "__main__":
    send_random_values()