import random
import requests

BASE_URL = "http://localhost:5000"
DEVICE_ID = "device-001"


def register_device():
    payload = {"device_id": DEVICE_ID, "metadata": {"platform": "android", "locale": "en"}}
    requests.post(f"{BASE_URL}/devices/register", json=payload, timeout=5)


def send_update():
    values = [random.random() for _ in range(10)]
    payload = {"weights": values, "metrics": {"loss": random.random()}}
    requests.post(f"{BASE_URL}/devices/{DEVICE_ID}/updates", json=payload, timeout=5)


def main():
    register_device()
    send_update()


if __name__ == "__main__":
    main()
