# Attack Simulator
"""
Module for simulating cyber attacks on the network topology.
Generates attack paths and compromised nodes.
"""
import random
from typing import Dict, List, Any
from backend.simulation.network_model import create_network, get_all_paths
from backend.config.settings import NETWORK_NODES


def simulate_attack() -> Dict[str, Any]:
    """
    Simulate an attack on the network by selecting a random attack path.

    Returns:
        Dict containing attack path, compromised nodes, and status
    """
    graph = create_network()

    # Start from Internet (external entry point)
    start_node = "Internet"

    # Possible target nodes (excluding Internet and Firewall for realism)
    target_nodes = [node for node in NETWORK_NODES if node not in ["Internet", "Firewall"]]

    if not target_nodes:
        return {
            "attack_path": [],
            "compromised_nodes": [],
            "status": "no_targets_available"
        }

    # Randomly select a target
    target_node = random.choice(target_nodes)

    # Get all possible paths from Internet to target
    possible_paths = get_all_paths(start_node, target_node)

    if not possible_paths:
        return {
            "attack_path": [],
            "compromised_nodes": [],
            "status": "no_path_found"
        }

    # Randomly select one path
    attack_path = random.choice(possible_paths)

    # Compromised nodes are all nodes in the path except the starting point
    compromised_nodes = attack_path[1:]  # Exclude "Internet"

    return {
        "attack_path": attack_path,
        "compromised_nodes": compromised_nodes,
        "target_node": target_node,
        "status": "simulated"
    }


def generate_attack_scenarios(num_scenarios: int = 5) -> List[Dict[str, Any]]:
    """
    Generate multiple attack scenarios.

    Args:
        num_scenarios: Number of scenarios to generate

    Returns:
        List of attack scenarios
    """
    scenarios = []
    for _ in range(num_scenarios):
        scenario = simulate_attack()
        scenarios.append(scenario)

    return scenarios


def get_attack_statistics(scenarios: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate statistics from attack scenarios.

    Args:
        scenarios: List of attack scenarios

    Returns:
        Dict with attack statistics
    """
    if not scenarios:
        return {}

    path_lengths = [len(s["attack_path"]) for s in scenarios if s["attack_path"]]
    avg_path_length = sum(path_lengths) / len(path_lengths) if path_lengths else 0

    compromised_counts = [len(s["compromised_nodes"]) for s in scenarios if s["compromised_nodes"]]
    avg_compromised = sum(compromised_counts) / len(compromised_counts) if compromised_counts else 0

    return {
        "total_scenarios": len(scenarios),
        "average_path_length": avg_path_length,
        "average_compromised_nodes": avg_compromised,
        "max_path_length": max(path_lengths) if path_lengths else 0
    }