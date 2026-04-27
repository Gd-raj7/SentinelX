#!/usr/bin/env python3
"""
Demo script for SentinelX API functionality.
This script demonstrates the key features of the SentinelX platform.
"""

import requests
import json
import time
from typing import Dict, Any

# API base URL
BASE_URL = "http://localhost:8000"

def print_section(title: str):
    """Print a section header."""
    print(f"\n{'='*50}")
    print(f" {title}")
    print(f"{'='*50}")

def make_request(method: str, endpoint: str, data: Dict = None) -> Dict:
    """Make an API request and return the response."""
    url = f"{BASE_URL}{endpoint}"

    try:
        if method.upper() == "GET":
            response = requests.get(url)
        elif method.upper() == "POST":
            response = requests.post(url, json=data)
        else:
            print(f"Unsupported method: {method}")
            return {}

        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error {response.status_code}: {response.text}")
            return {}

    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to API server. Make sure it's running with:")
        print("uvicorn backend.api.server:app --reload")
        return {}

def demo_api_root():
    """Demonstrate the API root endpoint."""
    print_section("API Root")
    response = make_request("GET", "/")
    if response:
        print(json.dumps(response, indent=2))

def demo_network_topology():
    """Demonstrate network topology endpoint."""
    print_section("Network Topology")
    response = make_request("GET", "/network")
    if response:
        print(json.dumps(response, indent=2))

def demo_attack_simulation():
    """Demonstrate attack simulation."""
    print_section("Attack Simulation")
    response = make_request("GET", "/simulate_attack")
    if response:
        print(json.dumps(response, indent=2))

def demo_traffic_analysis():
    """Demonstrate traffic anomaly analysis."""
    print_section("Traffic Anomaly Analysis")

    # Normal traffic
    print("\n--- Normal Traffic ---")
    normal_traffic = {
        "packet_rate": 100.0,
        "login_attempts": 5.0,
        "failed_requests": 10.0,
        "data_transfer_mb": 50.0
    }
    response = make_request("POST", "/analyze_traffic", normal_traffic)
    if response:
        print(json.dumps(response, indent=2))

    # Anomalous traffic
    print("\n--- Anomalous Traffic ---")
    anomalous_traffic = {
        "packet_rate": 500.0,
        "login_attempts": 50.0,
        "failed_requests": 100.0,
        "data_transfer_mb": 200.0
    }
    response = make_request("POST", "/analyze_traffic", anomalous_traffic)
    if response:
        print(json.dumps(response, indent=2))

def demo_multiple_scenarios():
    """Demonstrate multiple attack scenarios."""
    print_section("Multiple Attack Scenarios")
    response = make_request("GET", "/attack_scenarios/3")
    if response:
        print(json.dumps(response, indent=2))

def demo_network_risk():
    """Demonstrate network risk assessment."""
    print_section("Network Risk Assessment")
    response = make_request("GET", "/network_risk")
    if response:
        print(json.dumps(response, indent=2))

def main():
    """Run all demonstrations."""
    print("SentinelX API Demo")
    print("Make sure the API server is running with:")
    print("uvicorn backend.api.server:app --reload")
    print("\nStarting demonstrations...\n")

    demo_api_root()
    time.sleep(1)

    demo_network_topology()
    time.sleep(1)

    demo_attack_simulation()
    time.sleep(1)

    demo_traffic_analysis()
    time.sleep(1)

    demo_multiple_scenarios()
    time.sleep(1)

    demo_network_risk()

    print_section("Demo Complete")
    print("Visit http://localhost:8000/docs for interactive API documentation")

if __name__ == "__main__":
    main()