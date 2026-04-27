# Configuration settings for SentinelX
from typing import List, Tuple

# System settings
SYSTEM_NAME = "SentinelX"
VERSION = "1.0.0"

# Network topology nodes
NETWORK_NODES = [
    "Internet",
    "Firewall",
    "Web Server",
    "API Server",
    "Database"
]

# Network connections (edges)
NETWORK_CONNECTIONS = [
    ("Internet", "Firewall"),
    ("Firewall", "Web Server"),
    ("Web Server", "API Server"),
    ("API Server", "Database")
]

# Anomaly detection settings
THREAT_THRESHOLD = 1000  # Example threshold for traffic value

# Risk scoring weights
RISK_WEIGHTS = {
    "path_length": 10,
    "compromised_nodes": 5,
    "anomaly_score": 20
}

# Sample data path
SAMPLE_DATA_PATH = "backend/data/sample_network_logs.csv"