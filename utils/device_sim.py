
import random

def simulate_device_data():
    devices = {
        "Temperature Sensor": f"{random.randint(18, 32)} °C",
        "Humidity Sensor": f"{random.randint(30, 70)} %",
        "Light Sensor": f"{random.randint(100, 800)} lux",
        "Door Sensor": random.choice(["Open", "Closed"]),
        "Motion Detector": random.choice(["Detected", "Not Detected"]),
    }
    return devices
