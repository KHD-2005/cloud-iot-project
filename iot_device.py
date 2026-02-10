import requests
import random
import time

URL = "http://127.0.0.1:5000/api/events"

while True:
    payload = {
        "device_id": "sensor_01",
        "temperature": random.randint(20, 50),
        "motion": random.choice([0, 1])
    }

    requests.post(URL, json=payload)
    print("Sent:", payload)
    time.sleep(5)
