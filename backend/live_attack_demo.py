import requests
import random
import time

API = "http://127.0.0.1:8000"

print("Starting SentinelX Live Attack Simulation...\n")

attack_count = 1

while True:
    print("=================================")
    print(f"Simulated Attack #{attack_count}")
    print("=================================")

    try:
        # 1️⃣ Simulate attack path
        attack = requests.get(API + "/simulate_attack")
        print("Attack Path Prediction:")
        print(attack.json())

        # 2️⃣ Generate random traffic
        traffic_data = {
            "packet_rate": random.randint(40,150),
            "login_attempts": random.randint(1,30),
            "failed_requests": random.randint(0,20),
            "data_transfer_mb": random.randint(100,900)
        }

        # 3️⃣ Send traffic for AI analysis
        analysis = requests.post(API + "/analyze_traffic", json=traffic_data)

        print("\nTraffic Data Sent:")
        print(traffic_data)

        print("\nSentinelX Analysis:")
        print(analysis.json())

    except Exception as e:
        print("Error connecting to API:", e)

    attack_count += 1

    print("\nNext attack simulation in 2 seconds...\n")

    time.sleep(2)