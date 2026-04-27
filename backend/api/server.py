from fastapi import FastAPI
from backend.simulation.network_model import get_network_data
from backend.simulation.attack_simulator import simulate_attack
from backend.ai.anomaly_detector import detect_anomaly
from backend.ai.risk_scoring import calculate_risk_score
from backend.config.settings import SYSTEM_NAME
from backend.ai.anomaly_detector import detect_anomaly
from backend.ai.anomaly_detector import detect_anomaly
from backend.defense.defense_engine import defend
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from live_attack_demo import LiveAttackDemo

app = FastAPI(
    title="SentinelX API",
    description="AI Powered Cyber Defense Simulation Platform",
    version="1.0"
)

demo = LiveAttackDemo()

@app.get("/live_stream")
async def get_live_stream():
    """
    This is the cinematic 'Heartbeat'. 
    It runs one simulation step and returns the full state for the UI.
    """
    # 1. Trigger an attack simulation
    attack = demo.simulate_live_attack()
    
    # 2. Trigger traffic anomaly
    traffic = demo.simulate_traffic_anomaly()
    
    # 3. Calculate Session Averages
    avg_risk = demo.total_risk_score / max(demo.attack_count, 1)

    # 4. Return everything in one JSON for the UI
    return {
        "attack": {
            "target": attack['target_node'],
            "path": attack['attack_path'],
            "compromised": attack['compromised_nodes'],
            "risk_score": demo.total_risk_score # For the chart
        },
        "traffic": traffic,
        "stats": {
            "total_attacks": demo.attack_count,
            "anomalies": demo.anomaly_count,
            "avg_risk": round(avg_risk, 2)
        }
    }

# Keep your other endpoints (network, etc.)
@app.get("/network")
def network_topology():
    return demo.network_data

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)



@app.get("/")
def root():
    return {
        "message": "SentinelX Backend Running",
        "system": SYSTEM_NAME
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "system": SYSTEM_NAME
    }


@app.get("/network")
def network_topology():
    return get_network_data()


@app.get("/simulate_attack")
def attack_simulation():

    attack = simulate_attack()

    risk_score = calculate_risk_score(len(attack["attack_path"]))

    return {
        "attack_path": attack["attack_path"],
        "risk_score": risk_score,
        "status": attack["status"]
    }


@app.get("/analyze/{traffic_value}")
def analyze_traffic(traffic_value: int):

    analysis = detect_anomaly(traffic_value)

    return {
        "traffic_value": traffic_value,
        "analysis": analysis
    }

@app.post("/analyze_traffic")
def analyze_traffic(traffic: dict):
    threat = detect_anomaly(traffic)
    # This calls your function and gets {"action": "...", "status": "..."}
    defense = defend(threat) 

    return {
        "threat_analysis": threat,
        "defense_response": defense # Send this to the UI
    }