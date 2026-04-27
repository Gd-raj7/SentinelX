#!/usr/bin/env python3
"""
Live Attack Demo for SentinelX
Real-time cyber attack simulation and monitoring demonstration.
"""

import time
import random
import json
from datetime import datetime
from typing import Dict, Any, List

# Import SentinelX modules
from backend.simulation.network_model import get_network_data, create_network
from backend.simulation.attack_simulator import simulate_attack, generate_attack_scenarios
from backend.ai.anomaly_model import detect_anomaly
from backend.ai.risk_scoring import calculate_attack_risk, assess_network_risk
from backend.config.settings import SYSTEM_NAME


class LiveAttackDemo:
    """Live demonstration of SentinelX attack simulation and monitoring."""

    def __init__(self):
        self.network_data = get_network_data()
        self.attack_count = 0
        self.anomaly_count = 0
        self.total_risk_score = 0

    def print_header(self):
        """Print the demo header."""
        print(f"\n{'='*80}")
        print(f"🎯 {SYSTEM_NAME} - Live Attack Simulation Demo")
        print(f"{'='*80}")
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Network: {len(self.network_data['nodes'])} nodes, {len(self.network_data['connections'])} connections")
        print(f"{'='*80}\n")

    def display_network_status(self):
        """Display current network topology."""
        print("🏗️  NETWORK TOPOLOGY")
        print("-" * 40)
        for node in self.network_data['nodes']:
            print(f"  • {node['id']} ({node['type']})")

        print(f"\n📡 CONNECTIONS:")
        for conn in self.network_data['connections']:
            print(f"  {conn[0]} → {conn[1]}")
        print()

    def simulate_live_attack(self) -> Dict[str, Any]:
        """Simulate a single attack and return results."""
        self.attack_count += 1

        print(f"🚨 ATTACK #{self.attack_count} DETECTED")
        print("-" * 40)

        # Simulate attack
        attack = simulate_attack()

        # Calculate risk
        risk = calculate_attack_risk(attack)
        self.total_risk_score += risk['total_score']

        # Display attack details
        print(f"🎯 Target: {attack['target_node']}")
        print(f"🛣️  Attack Path: {' → '.join(attack['attack_path'])}")
        print(f"💥 Compromised: {', '.join(attack['compromised_nodes'])}")
        print(f"⚠️  Risk Score: {risk['total_score']:.1f} ({risk['risk_level']})")

        # Show risk breakdown
        breakdown = risk['breakdown']
        print(f"   Path Risk: {breakdown['path_risk']:.1f}")
        print(f"   Node Risk: {breakdown['node_risk']:.1f}")
        print(f"   Anomaly Risk: {breakdown['anomaly_risk']:.1f}")

        return attack

    def simulate_traffic_anomaly(self):
        """Simulate network traffic with potential anomalies."""
        print(f"\n📊 TRAFFIC ANALYSIS #{self.attack_count}")
        print("-" * 40)

        # Generate random traffic data (sometimes anomalous)
        is_anomalous = random.random() < 0.3  # 30% chance of anomaly

        if is_anomalous:
            traffic_data = {
                'packet_rate': random.uniform(400, 800),
                'login_attempts': random.uniform(30, 80),
                'failed_requests': random.uniform(80, 150),
                'data_transfer_mb': random.uniform(150, 300)
            }
        else:
            traffic_data = {
                'packet_rate': random.uniform(50, 150),
                'login_attempts': random.uniform(1, 10),
                'failed_requests': random.uniform(5, 20),
                'data_transfer_mb': random.uniform(20, 80)
            }

        # Analyze traffic
        result = detect_anomaly(traffic_data)

        # Display results
        print(f"📈 Traffic Metrics:")
        for key, value in traffic_data.items():
            print(f"   {key}: {value:.1f}")

        print(f"\n🔍 Analysis: {result['status']} ({result['severity']})")
        print(f"🎯 Confidence: {result['confidence']:.2f}")
        print(f"💬 Explanation: {result['explanation']}")

        if result['status'] == 'ANOMALY DETECTED':
            self.anomaly_count += 1

        return result

    def display_statistics(self):
        """Display current session statistics."""
        avg_risk = self.total_risk_score / max(self.attack_count, 1)

        print(f"\n📊 SESSION STATISTICS")
        print("-" * 40)
        print(f"Total Attacks Simulated: {self.attack_count}")
        print(f"Anomalies Detected: {self.anomaly_count}")
        print(f"Average Risk Score: {avg_risk:.1f}")
        print(f"Anomaly Rate: {(self.anomaly_count / max(self.attack_count, 1)) * 100:.1f}%")

    def run_demo(self, num_attacks: int = 5, delay: float = 2.0):
        """Run the live attack demonstration."""
        self.print_header()
        self.display_network_status()

        print("🚀 Starting live attack simulation...\n")

        for i in range(num_attacks):
            # Simulate attack
            attack = self.simulate_live_attack()

            # Sometimes analyze traffic
            if random.random() < 0.6:  # 60% chance
                self.simulate_traffic_anomaly()

            # Show statistics every few attacks
            if (i + 1) % 3 == 0:
                self.display_statistics()

            # Delay between attacks
            if i < num_attacks - 1:
                print(f"\n⏳ Next attack in {delay} seconds...")
                time.sleep(delay)

        # Final statistics
        print(f"\n{'='*80}")
        print("🏁 DEMO COMPLETE")
        self.display_statistics()

        # Network risk assessment
        print(f"\n🌐 OVERALL NETWORK RISK ASSESSMENT")
        print("-" * 40)
        network_risk = assess_network_risk({
            'active_connections': random.randint(100, 200),
            'failed_auth_attempts': random.randint(5, 20),
            'unusual_traffic_patterns': random.randint(2, 10)
        })
        print(f"Network Risk Score: {network_risk['network_risk_score']:.1f}")
        print(f"Risk Level: {network_risk['risk_level']}")

        print(f"\n{'='*80}")
        print("🎉 SentinelX Demo Complete!")
        print("💡 The system successfully detected and analyzed cyber threats in real-time.")
        print(f"{'='*80}\n")

    def interactive_mode(self):
        """Run in interactive mode for manual control."""
        self.print_header()
        self.display_network_status()

        print("🎮 INTERACTIVE MODE")
        print("Commands:")
        print("  'attack' - Simulate an attack")
        print("  'traffic' - Analyze traffic")
        print("  'stats' - Show statistics")
        print("  'network' - Show network topology")
        print("  'quit' - Exit")
        print("-" * 40)

        while True:
            try:
                cmd = input("\n🔹 Enter command: ").strip().lower()

                if cmd == 'attack':
                    self.simulate_live_attack()
                elif cmd == 'traffic':
                    self.simulate_traffic_anomaly()
                elif cmd == 'stats':
                    self.display_statistics()
                elif cmd == 'network':
                    self.display_network_status()
                elif cmd == 'quit':
                    print("👋 Goodbye!")
                    break
                else:
                    print("❌ Unknown command. Try: attack, traffic, stats, network, quit")

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break


def main():
    """Main function to run the demo."""
    demo = LiveAttackDemo()

    # Check if running in interactive mode
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--interactive':
        demo.interactive_mode()
    else:
        # Run automated demo
        demo.run_demo(num_attacks=5, delay=1.5)


if __name__ == "__main__":
    main()