from sklearn.ensemble import IsolationForest
import numpy as np

# Train simple anomaly model
model = IsolationForest(contamination=0.1)

# Fake training data (normal traffic)
normal_data = np.array([
    [50,5,2,200],
    [60,4,3,180],
    [45,6,2,220],
    [55,5,1,210],
])

model.fit(normal_data)

def detect_anomaly(traffic):

    features = np.array([[
        traffic["packet_rate"],
        traffic["login_attempts"],
        traffic["failed_requests"],
        traffic["data_transfer_mb"]
    ]])

    prediction = model.predict(features)

    if prediction[0] == -1:
        return {
            "status": "ATTACK DETECTED",
            "risk_score": 85
        }

    return {
        "status": "NORMAL TRAFFIC",
        "risk_score": 15
    }